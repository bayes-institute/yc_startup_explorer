# Faster VLM Fine-Tuning With Materialized Model Features in LanceDB

**URL:** https://www.lancedb.com/blog/faster-vlm-fine-tuning-with-materialized-model-features-in-lancedb
**Description:** How Lance format and LanceDB's Enterprise feature engineering platform make VLM fine-tuning faster by materializing expensive multimodal features once and training from those columns.

---

## Faster VLM Fine-Tuning With Materialized Model Features in LanceDB

### The key idea: Materialize the expensive part, once

The solution follows straight from the problem: if the vision tower returns the same embeddings every epoch, we should compute them once and store them. So we run each image through the vision tower a single time and write the result into a column on the same table, vision_tower_hiddens.

Our running example throughout is Qwen2.5-VL-3B, fine-tuned with QLoRA on TextVQA, a benchmark that asks the model to answer questions about text written inside an image. At that model’s 560px input size, each image reduces to 400 tokens at the language model’s hidden size of 2048, so the materialized column holds a fixed-size fp16[400, 2048] tensor per row.

The first step of any training workflow is data curation: locating high-quality slices of the data to train on. TextVQA rewards text-dense images, so a strong example might be a book photographed with its pages open. Starting from one such example, a vector search over the CLIP image embeddings already in the table pulls back the rows whose images look most similar:

Python
# fan out from one good example to visually similar images
similar = (table.search(seed_image_embedding, vector_column_name="image_emb")
                .limit(4).to_arrow())

The top-3 results most similar to the seed image (books with their pages open)

Combined with ordinary scalar filters (an OCR-token-count threshold for text density, or keyword matches on the question), searching with vector, full-text search and filters make it straightforward to isolate the examples worth training on, without ever leaving the table.

### Benefit 1: Creating the feature is cheap

When operating over Parquet-based table formats, adding a new column means rewriting the dataset (or large parts of it), because of Parquet’s row-group design and how data is laid out on disk. For a large multimodal corpus where every row already stores image bytes, that’s an enormous amount of data to rewrite just to add on one derived feature column (that could be tiny in comparison to the full table).

To avoid this problem, teams typically leave the original data alone, write the new feature to separate files, and join everything back at load time. Even though the write stays cheap, there’s now a coordination problem to manage, which can slow down experimentation over time, as ad hoc scripts need to be written to manage and track what changed.

Lance is built for data that grows in two dimensions (rows and columns). It’s called “data evolution”. Appending a column writes only that column’s data plus a new version of the table’s manifest; the existing columns are never rewritten. The new feature lands in the same table as the data it describes, with versioning and provenance baked into the whole design.

This is the capability we need to materialize a feature column. We connect through LanceDB, open the table, and grow its schema with add_columns. For a column the database can compute on its own, we hand it a SQL expression and Lance materializes the values into a new column, leaving the existing data untouched:

Python
import lancedb

db = lancedb.connect("data")          # directory holding the table
table = db.open_table("textvqa")

# a cheap derived column, computed in-database, no rewrite of the existing columns
table.add_columns({"question_length": "length(question)"})

The expensive columns grow the schema the same way: vision_tower_hiddens is just another column on this table, but the heavy lifting happens in a separate backfill step. That backfill can be applied manually by constructing PyArrow records in batches, and looping through the entire dataset, but Geneva (the feature engineering package that ships with LanceDB Enterprise) makes this a lot simpler, and we’ll get to it in Benefit 3.

### Benefit 2: Reading it back during training is cheap

Training hammers the storage layer with shuffled batches of random rows every epoch, with the occasional full scan mixed in. Lance is quick at both, and a big reason is how it stores fixed-shape columns like vision_tower_hiddens. When every row has the same number of values, Lance can preserve that fixed-width layout instead of treating each row as an arbitrary-length nested list.

Parquet does not currently have a native fixed-size-list logical type equivalent to Arrow’s FixedSizeList<T>[N]. Fixed-size tensors are typically represented as Parquet LISTs, which means the reader has to decode nested-list structure, including repetition/definition-level metadata, and map it back into the desired in-memory tensor layout. That extra structural work is unnecessary when the shape is known and fixed.

Fixed-width layout also helps random access. Since every row takes the same amount of space, Lance can jump straight to the stored chunk that contains row N and read the exact slice it needs.. A shuffled batch can therefore be served with predictable, targeted reads. Parquet random access is generally bounded by row-group/page granularity, so fetching scattered rows often means reading and decoding more surrounding data than the batch actually needs. That read amplification is what hurts shuffled throughput.

To see the gap in practice, we mirrored two column groups to uncompressed Parquet and timed their sequential and shuffled reads against Lance:

Read throughput on this small multimodal table of 1,000 rows. The Parquet data is uncompressed, so this compares layout and access patterns, not a specific codec. Higher is better. The full code to reproduce this benchmark is available in the example repo.

For the access patterns training data loaders commonly use, Lance is faster than Parquet. Shuffled raw batches stay fast (2,613 rows/s in Lance vs 352 in Parquet), and on the materialized fp16 vision vectors Lance is ~16x faster even sequentially (1,452 vs 90). Parquet’s fp16 shuffled read is slow enough that we skip it in this benchmark, while Lance’s holds up at 2,149 rows/s.

### Benefit 3: Iterating on the feature is fast

A multimodal dataset rarely stays still for long. Feature engineering work starts with something trivial like counting OCR tokens (a CPU function that runs in seconds), then grows into something heavy like running a frozen vision tower over the whole corpus on a GPU. The cheap end is easy to script, but the expensive end is where iteration slows down, because now you’re hand-rolling batching, GPU placement, checkpointing, and retries just to compute one column.

Benefit 1 showed how the Lance format makes backfilling into new columns cheap, but something still needs to compute the values. LanceDB's Enterprise platform (through Geneva) provides that engine. You define a feature as a Python UDF, and the same abstraction works whether it’s a one-line CPU function or a stateful class that lazy-loads a model onto the GPU:

Python
import pyarrow as pa
from geneva.transformer import udf

@udf(data_type=pa.int32(), input_columns=["ocr_tokens"])
def ocr_token_count(ocr_tokens: list[str] | None) -> int:    # Tier 1: CPU, runs in seconds
    return len(ocr_tokens) if ocr_tokens else 0

@udf(data_type=pa.list_(pa.float16(), 400 * 2048), input_columns=["image"])
class VisionTowerEmbedder:                                   # Tier 3: loads Qwen's ViT on GPU
    def __call__(self, image: bytes) -> list[float]:
        ...   # decode -> frozen vision tower -> fp16[400, 2048]

To materialize a new column, we register the UDF on the table and let Geneva run the backfill across the corpus, distributing the work, checkpointing progress, and scaling concurrency so we don’t have to:

Python
import geneva

g = geneva.connect("data")
table = g.open_table("textvqa")

table.add_columns({"vision_tower_hiddens": VisionTowerEmbedder})
table.backfill("vision_tower_hiddens", concurrency=8)

Using these patterns, you can easily define transforms from the cheap Tier 1 text columns used to curate a training slice, through a Tier 2 perceptual hash for near-duplicate detection, all the way to the Tier 3 GPU embeddings the training loop reads.

### How fine-tuning is done

Let’s briefly go over the fine-tuning task that’s enabled by the steps above. TextVQA is a harder variant of conventional visual question answering: the model has to answer questions about text that appears inside the image, for example:

The name of the vendor on a receipt
The brand name on a sugar packet
The time on a phone screen

The task expects the model to actually reason over the image and its textual contents rather than just recognize the objects in it. The base model we’ll use is Qwen2.5-VL-3B-Instruct, and our goal is to improve its performance by fine-tuning it with the QLoRA method.

A single TextVQA row contains both the raw example used for exploration and the derived columns the training loop consumes. We backfill the expensive features once in LanceDB, then the Permutation API reads only the columns needed for each shuffled batch.

#### Keeping fine-tuning small with QLoRA

Fine-tuning a model this size the naive way means updating all of its billions of weights, which needs a matching amount of GPU memory. QLoRA gets around that on two fronts. LoRA (Low-Rank Adaptation) freezes the base model and trains only a small set of low-rank adapter matrices inserted into the language model’s attention projections, so we update a tiny fraction of the weights.

The “Q” (quantized LoRA) loads that frozen base in 4-bit precision, shrinking its memory footprint further. Together they bring a 3B vision-language model within reach of a single small GPU, around 5 GB of VRAM in this example.

#### From the table into the model

The vision tower stays frozen throughout fine-tuning, which is exactly why we could materialize its output ahead of time. So we take it out of the training model altogether and load only the 4-bit quantized language model with its LoRA adapters.

Each training step pulls a shuffled batch of the materialized columns through LanceDB’s Permutation API, the abstraction we mentioned in Benefit 2. It gives AI engineers a simple way to express shuffled, projected reads, while underneath it leans on everything the Lance format provides: fixed-size list columns fetched by offset and streamed to the GPU as Arrow batches, with no row groups to re-decode and no per-row Python overhead.

Python
from lancedb.permutation import Permutation

perm = (
    Permutation.identity(table)
    .select_columns(["vision_tower_hiddens", "input_ids", "attention_mask", "labels"])
    .with_format("arrow")
)

This yields a stream of Arrow record batches, one per step. A small collate function turns each batch into the tensors the model expects, reshaping the flat vision_tower_hiddens back into [batch, 400, 2048] and converting the token columns into integer tensors:

Python
import torch

def collate(batch):                      # batch: a pa.RecordBatch from the Permutation
    n = batch.num_rows
    vision = batch.column("vision_tower_hiddens").values.to_numpy(zero_copy_only=False)
    return {
        "vision_hiddens": torch.from_numpy(vision.reshape(n, 400, 2048)),   # fp16
        "input_ids":      torch.tensor(batch.column("input_ids").to_pylist()),
        "attention_mask": torch.tensor(batch.column("attention_mask").to_pylist()),
        "labels":         torch.tensor(batch.column("labels").to_pylist()),
    }

The last step is to put the vision embeddings where the model expects them. The prompt reserves one <|image_pad|> slot per vision token (400 per image), and we drop the materialized vision_tower_hiddens into exactly those positions before the language model runs:

#### One training loop, end to end

What makes this loop “end to end” is that everything it touches lives in one Lance table: raw image blobs, CLIP embeddings, OCR metadata, and the derived vision_tower_hiddens and token columns. There’s no constellation of bespoke files, databases, and formats to stitch together, the kind that traditional training infrastructure usually accumulates over time.

Because the data sits in one place and in the right shape, wiring it into training is “boring” in the best way possible: the data loader and forward pass shown above are ordinary PyTorch code. We didn’t need to rewrite the training loop; we just pointed it at a Lance table. The data layer does the heavy lifting, so the model training code stays as it was.

In this end-to-end example, the fine-tuning run completed in ~15 minutes (on an H100 GPU) and the held-out curated validation split produced the following results:

Model	TextVQA accuracy
Base Qwen2.5-VL-3B-Instruct	0.799
QLoRA fine-tuned version	0.820

Although a 2.1 pp gain is relatively modest, it serves as a proof point that the pipeline trains well end to end. Using this methodology, it’s possible to train a better base model on more data to push the gains up even further.

### Takeaway: Faster training lifecycles

In this post, we demonstrated how the Lance format's performance and the platform's abstractions come together to compress the model training and fine-tuning lifecycle. We curated a training slice with vector search and filters, pre-computed features with LanceDB's feature-engineering library, persisted them to the same Lance table as the raw data, and leaned on the performance benefits of the Lance format to keep the end-to-end loop fast.

The gains from using LanceDB aren’t purely about model performance on the task. An AI researcher can test out their ideas far more rapidly by writing out their transformation logic and letting the system handle the scale and distribution of the compute. And every one of those ideas benefits from the performance optimizations in the underlying Lance format layer, which come together in two ways: fast random access and scans on the exact kind of data training sees, and, just as importantly, cheap data evolution that lets researchers add as many new columns as they need without any full table rewrites.

If you’re an AI researcher, going from idea → implementation → validation has never been this straightforward.

To reproduce the full pipeline end to end, including the curation, exploration, and evaluation steps, dig into the resources below:

Resource	What's in it
Docs walkthrough	The full VLM fine-tuning tutorial, explained
Full code	Runnable notebook, Geneva UDFs, dataloader, training, and evals
More LanceDB training examples	Several end-to-end training examples with LanceDB

#### ⚡ Multi-Bit RaBitQ Without Refine, 🌋 Bytedance’s Lance-Based AI Stack, 🤖 Lance for Embodied AI Data

ChanChan Mao
•
July 31, 2026

#### Feature Engineering for Multimodal Data: From Laptop to Cluster with LanceDB

Justin Miller
•
August 5, 2026

#### Why CrewAI Rebuilt Agent Memory on LanceDB, Powering 2B+ Agent Executions

CrewAI
•
July 23, 2026
