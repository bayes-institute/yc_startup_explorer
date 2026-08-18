# Making a Dataloader for Scale and Flexibility Without Compromises

**URL:** https://www.guidelabs.ai/post/dataloader-how-we-built/
**Description:** Why and how we built a custom dataloader for training models at scale with concepts without compromises.

---

## Guide Labs

## Making a Dataloader for Scale and Flexibility Without Compromises

## Why we built a dataloader

Implementing your own dataloader in PyTorch with torch.utils.data.DataLoader is easy if you can have all of the data in memory or can just read local files sequentially. However, this stops being feasible for large scale datasets and distributed settings. Our pre-training corpus is 1.1 trillion tokens, about 4TB of token data (assuming 32bits per token), for which we need multiple shuffled versions as we run multiple epochs. This level of scale is far beyond what torch.utils.data.DataLoader can efficiently handle.

There are existing solutions to solve this scaling challenge, such as litdata, nanotron’s TokenizedBytes or nanosets, and OLMo-core’s dataloader. Unfortunately, because all of these solutions work on either strictly token-streams or documents, none of these were sufficient for our concept-oriented model training, where we annotate token-spans in a token-stream with concepts.

Mode:
stream-with-metadata
documents
stream
Observation index:
Window size:

Stream with metadata: Observations are windows of tokens or more generally any fixed size data. All tokens are concatenated, such it's effectively one large document. Additionally, there is metadata attached to spans of tokens. The metadata have no restriction on their content. In this example, you can see how an observation index maps to a span of tokens, and how that span of tokens connects to the metadata (document ID and concepts).

Metadata (document ID + concepts)
facts/sun
Astronomical object, Energy source, High temperature
facts/horse
Mammal, Large body size, Quadruped
Token stream
Observation index:
0
1
2
3
The
Sun
is
a
very
large
hot
ball
of
glowing
gas
at
the
center
of
our
solar
system.
<eos>
A
horse
is
a
large,
four-legged
animal.
It
has
a
long
face
and
strong
legs
with
hooves.
<eos>
Selected
Unselected (grayed)
Hover tokens/slots to change observation index

##### Metadata (document ID + concepts)

facts/sun
Astronomical object, Energy source, High temperature
facts/horse
Mammal, Large body size, Quadruped

##### Token stream

Observation index:
0
1
2
3
The
Sun
is
a
very
large
hot
ball
of
glowing
gas
at
the
center
of
our
solar
system.
<eos>
A
horse
is
a
large,
four-legged
animal.
It
has
a
long
face
and
strong
legs
with
hooves.
<eos>

Selected
Unselected (grayed)
Hover tokens/slots to change observation index

### Concepts: neither documents nor token-streams

Dataloaders work typically either in a token-stream mode or document mode. In a token-stream model, multiple documents are concatenated into one really large document. Each observation is then a slice from this really long document, where the slice’s size depends on the context-window. This mode is used in pre-training and mid-training, where adding padding tokens is a big waste of computation and where the context-window can change due to either debugging or long-context training.

In document mode, each observation matches exactly one document; this is how dataloading typically works. This mode is often used during post-training, where documents are multi-turn conversations, and we want the context-window to start with the special tokens used to wrap each message.

What is missing from these standard categories is how to associate additional data (metadata) with a span of tokens in the token-stream. This metadata could be a list of concepts related to a chunk of tokens, or it could simply be a document ID used for traceability when debugging. We call this “stream-with-metadata”. Existing solutions don’t support this, hence we had to build it.

Our solution not only supports stream-with-metadata, it also avoids many of the typical compromises we have found in other dataloaders when training at scale. Therefore, we also implemented support for the typical documents and token-stream modes, such we can benefit from these advantages in all situations.

### What makes a great dataloader at scale

The need for concepts was on its own enough motivation for us to build a new dataloader. However, before diving into how we built it, it’s worth reflecting on the hard lessons we and others have learned, when it comes to dataloading at scale.

HuggingfaceTB’s The Smol Training Playbook  provides an excellent narrative and explanation of the challenge of training at scale, and generally matches our experiences. We are here summarizing those experiences.

#### Minimize data transfer and coldstart time

HuggingfaceTB initially used Weka, where data is kept on S3 and then transferred to a local network drive. Unused data is evicted from the local network drive and then has to be refetched later, which halves their throughput  .

As an alternative, HuggingfaceTB transferred 24TB to each node from S3, which took 1h 30min  . This is critical downtime for when a node goes down and makes debugging very slow.

Our solution is to keep all the data on a network attached filesystem (we use Oracle’s File Storage Service), and designed the dataloader such that each rank’s process only loads the data it needs at that specific time. This avoids slow coldstart and avoids saturating the bandwidth with unused data.

#### Use constant-time O(1) reads

HuggingfaceTB experienced large drop spikes in throughput, due to internal indexes in nanosets, which grow unboundedly  . They switched to TokenizedBytes, which didn’t have this issue.

Our solution is to build our indices and entire read pipeline, such that loading one observation takes the same time as loading any other observation.

#### Use perfect uniform shuffles without replacement

After HuggingfaceTB switched to TokenizedBytes they experienced a more noisy loss curve, because each observation in a batch would come from the same document  . They solved this by pre-shuffling the dataset offline and then holding separate copies for each epoch.
Early on in our research phase, we developed a dataloader that split our dataset into shards (collections of documents, similar to litdata), where shuffling was done within each shard. However, training with this dataloader resulted in noisy loss curves because rare concepts weren’t present across all shards.

Loading...

Using a sharded shuffle can cause convergence to be chaotic on non-smooth, which usually leads to major issues for long training runs. Using a perfectly uniform shuffle fixes this.

Our solution is to design a dataloader that allows us to sample without replacement (i.e. shuffling) across the entire dataset. Doing this while also satisfying constant-time reads and avoiding slow coldstarts was a challenge. However, it meant we don’t need to store multiple differently shuffled versions of the same dataset.

#### Design for testability in distributed settings

Early on, we used litdata for our post-training experiments. However, we discovered that it would truncate observations after 1 epoch when used in a multi-node setting.

Loading...

Number of tokens per batch over training. Litdata shows a sudden drop after 1 epoch when used in a multi-node setting; our dataloader maintains consistency across epochs.

Testing in distributed settings is difficult and time-consuming, as it requires an elaborate CI system that provides distributed setting and all the communication slows down testing which in practice reduces the amount of tests that can reasonably be done.

Our solution is to design a dataloader where there is never any communication between ranks, besides just knowing the rank-index, total number of ranks, and the initial. This way we can easily test if the dataloader loads the intended data when running in a distributed system, without actually needing a distributed system.

#### Consider prefetching and accurate checkpoints simultaneously

Training an 8B language model takes considerable computational resources and hardware failures at scale are unavoidable. Therefore, when hardware failure eventually causes a crash, it’s important to be able to resume training from the exact point that a checkpoint was saved. This does not only include the weights but also the dataloader’s exact position in the dataset, such that data is neither skipped nor duplicated.

Another consideration is prefetching. Reading data from the local disk or network attached storage to pinned memory takes time. To prevent data reading from halting training, observations should be prepared in advance in the background; this background processing is called prefetching.

Using litdata in our post-training experiments, we discovered that checkpoints were not always exact and would often shift by one batch. From our debugging, we hypothesize that this issue is because litdata saves the position after data has been prefetched, meaning checkpoints are saved as if the prefetched data has already been used.
OLMo-core implements its own dataloader, which does accurate checkpointing but doesn’t do any prefetching.

These examples emphasize the importance of designing the checkpointing and prefetching together. A somewhat counterintuitive insight, as these two tasks are often considered independently. Our solution designs these two aspects to work together seamlessly.

### Our functional and performance requirements

After using different dataloaders ourselves and reading others’ experiences, it was clear that there wasn’t anything which met all our requirements. The dataloaders we found all had some limitations, and if we had tried to maneuver in our concept annotations, those limitations would only have gotten worse.

Considering all this, we therefore made the call to make our own dataloader designed for large scale training and streaming-with-metadata. This dataloader should satisfy our entire wishlist of functional and performance requirements.

Functional requirements:
Supports both streaming and document data: Streaming data is where multiple texts are tokenized and concatenated to fill the context window. Document data is where data isn’t pre-concatenated, allowing content to be padded when making a batch.
Supports complex streaming metadata: Streaming content can have additional metadata attached spanning multiple tokens (e.g., document ids for traceability or, in our case, concept annotations spanning token-chunks).
Fully flexible data formats: Both documents and streaming metadata can contain any information, using user-defined encoders and decoders.
Multiplex streaming data: Streaming content can consist of multiple values, not just a single token-id stream. For example, pairing token ids with token-wise concepts or streaming video frames; it is all supported.
Uniform global shuffling: The whole dataset is shuffled uniformly for each epoch, there are no sharded or local shuffles.
Exact checkpointing: The dataloader is stateful, such that checkpointing remembers the exact position in the dataset and the shuffling order.
Performance requirements:
Designed for HPC systems: Designed to be used with parallel I/O filesystems. Although it works for local filesystems too and supports remote adapters (e.g. HTTP or S3).
Online shuffling: Shuffling runs online, with no startup cost. Shuffling works at all dataset sizes, and theoretically improves as the dataset size increases.
Zero communication overhead: In distributed settings, there is no communication between ranks (GPUs and nodes), allowing for practically infinite scale.
Zero read overhead: Only the data that is used by the rank will be read by the rank, thus saving time and bandwidth.
Zero copy overhead: Data is only read once from the file system and directly exposed to a PyTorch/NumPy buffer. At no point is data copied between buffers, thus saving time and memory.
Background data streaming: Data is transferred while training and the dataloader supports internal read buffering. This ensures that the model training never waits for data and allows for instant startup of the training process.
GIL-free indexing: All index calculations are done outside of the GIL, freeing the GIL to work on your training and not the dataloading.

#### Functional requirements:

Supports both streaming and document data: Streaming data is where multiple texts are tokenized and concatenated to fill the context window. Document data is where data isn’t pre-concatenated, allowing content to be padded when making a batch.
Supports complex streaming metadata: Streaming content can have additional metadata attached spanning multiple tokens (e.g., document ids for traceability or, in our case, concept annotations spanning token-chunks).
Fully flexible data formats: Both documents and streaming metadata can contain any information, using user-defined encoders and decoders.
Multiplex streaming data: Streaming content can consist of multiple values, not just a single token-id stream. For example, pairing token ids with token-wise concepts or streaming video frames; it is all supported.
Uniform global shuffling: The whole dataset is shuffled uniformly for each epoch, there are no sharded or local shuffles.
Exact checkpointing: The dataloader is stateful, such that checkpointing remembers the exact position in the dataset and the shuffling order.

#### Performance requirements:

Designed for HPC systems: Designed to be used with parallel I/O filesystems. Although it works for local filesystems too and supports remote adapters (e.g. HTTP or S3).
Online shuffling: Shuffling runs online, with no startup cost. Shuffling works at all dataset sizes, and theoretically improves as the dataset size increases.
Zero communication overhead: In distributed settings, there is no communication between ranks (GPUs and nodes), allowing for practically infinite scale.
Zero read overhead: Only the data that is used by the rank will be read by the rank, thus saving time and bandwidth.
Zero copy overhead: Data is only read once from the file system and directly exposed to a PyTorch/NumPy buffer. At no point is data copied between buffers, thus saving time and memory.
Background data streaming: Data is transferred while training and the dataloader supports internal read buffering. This ensures that the model training never waits for data and allows for instant startup of the training process.
GIL-free indexing: All index calculations are done outside of the GIL, freeing the GIL to work on your training and not the dataloading.

## Designing and building a dataloader for scale

When starting out with designing any complex piece of software, it’s useful to first think about what the functional requirements are and how they inform the solution.

Because our requirements include online and uniform shuffling of the whole dataset multiple times, without keeping multiple copies of the same dataset, the data storage should be random addressable.
Because we need precise checkpoints and data should be distributed without communication, the observations should be representable by a sequential numerical index.

These two observations work quite well together. Essentially, we can think of the dataset as a list (dataset) that isn’t loaded into memory, and then select elements from it using a plain list-index (e.g. dataset[i] = {token_ids: [1,2,7,5], concepts: [14, 25]}. How we achieve this is covered in Data layouts for zero-overhead and zero-copy reads. For now, we will just assume it’s possible.

We will also assume it’s possible to map a sequential index (e.g. 2 from range(1000)) to a seeded and shuffled position (e.g. shuffle(2, seed) = 593), such that no two index maps to the same position, given the same seed, and we will assume this can be done on-the-fly in constant time and constant memory. How we do this is covered in Online constant-time distributed shuffling using Feistel Networks.

### Zero-communication distributed dataloading

With random access (dataset[i]) and shuffle (shuffle(i, seed)) components put aside, we can focus on the high-level pipeline: how we distribute data and do checkpointing.

The central idea is that if we represent all observations as indices from 0 to len(dataset), we can distribute observations to each rank using range(rank, len, ranks) . This will skip observations by the number of ranks (ranks) on each rank and offset the starting position by the rank index itself. We can also track how many observations have been read, and offset the starting position when resuming from a checkpoint with range(start + rank, len, ranks).

Length:
Ranks:
Start:

This example shows a series of 16 observation(s) that are mapped across 4 rank(s). The first 0 observation(s) are skipped, and the remaining observations are distributed equally across the ranks. Tail observations can be skipped to ensure an even distribution across the ranks.

Natural Order (i)
0
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
Grouped by Rank (i)
Rank 0
0
4
8
12
Rank 1
1
5
9
13
Rank 2
2
6
10
14
Rank 3
3
7
11
15
Active (in global batch)
Skipped (before start or uneven tail)

With this design, the reset is just applying the shuffling to the indices, gathering the data, batching the data, and finally pinning the data. Essentially, our implementation looks like this:

from itertools import batched
from functools import partial

def make_dataloader[DataT](
  dataset: Sequence[DataT],
  collate_fn: Callable[[DataT], torch.Tensor],
  epoch: int = 0,
  checkpoint: int = 0,
  rank: int = 0,
  ranks: int = 1,
  batch_size: int = 1,
  prefetch: int = 0
):
    indices = range(checkpoint*batch_size*ranks + rank, len(dataset), ranks)
    shuffled = map(partial(shuffle, seed=epoch), indices)
    data = map(lambda i: dataset[i], shuffled)
    batches = batched(data, batch_size)
    concatted = map(collate_fn, batches)
    pinned = map(lambda batch: batch.pin_memory(), concatted)
    prefetched = prefetcher(pinned, prefetch)
    return pinned

The actual implementation is a little more complicated, because we want each part to happen in a thread such that it doesn’t block the main process. We also haven’t discussed how prefetching (prefetcher) is done, and we need to support when collate_fn outputs multiple tensors. However, these details are easily handled using torchdata.nodes. Other than this, and a couple of extra details regarding epochs and updating the checkpoint state, the flow and logic is exactly as shown.

##### Natural Order (i)

0
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15

##### Grouped by Rank (i)

Rank 0
0
4
8
12
Rank 1
1
5
9
13
Rank 2
2
6
10
14
Rank 3
3
7
11
15

Active (in global batch)
Skipped (before start or uneven tail)

### Online constant-time distributed shuffling using Feistel Networks

As established, we need a function shuffle(i, seed) that given a seed can map any index i in the range 0 to len(dataset) to an index in that same range, while ensuring that no two indices map to the same index, i.e., it should perform random sampling without replacement, better known as shuffling.

If we just needed random sampling with replacement, the solution would be simple. We can do that with numpy.default_rng(seed).integers(0, len(dataset)). However, using this would mean that in each epoch one observation can be read multiple times or zero times, where we need each observation to be read exactly once and by only one of the ranks.

Random sampling without replacement can be done using numpy.argsort on random numbers, it’s essentially numpy.argsort(np.default_rng(seed).uniform(size=len(dataset)) . NumPy even has a built-in function for this, numpy.default_rng(seed).permutation(len(dataset)), that essentially does the same. However, both of these implementations require precomputing and storing the entire shuffle mapping for the entire dataset. With 1.1 trillion tokens and a context length of 4096 tokens, that becomes 268 million indices or approximately 1GB of indices (assuming 32-bit integers). While this is certainly feasible at this scale, it would become infeasible at even larger scales. Additionally, it takes about 1 minute to compute the shuffle map. During this time, it’s not even possible to terminate the process using Ctrl+C, which makes for a rather frustrating development experience. A good development experience is not something to underestimate, as it is essential for an efficient development cycle. Still knowing this was an option at our current scale, was what gave us the confidence to choose the index-based distribution strategy discussed in Zero-communication distributed dataloading.

However, it turns out there is a much better solution, which allows us to compute the shuffle map on demand in O(1) memory and time rather than precomputing it, which eliminates both the memory and precompute issues. That solution is called a Feistel Network  .

Input (16-bit):
Seed:
Rounds:

The input index 42 is shuffled to the 16-bit range (0 to 65535), using a seeded Feistel network (seed 1234 and 4 rounds) and becomes the output index 46430. The visualization shows the bit operations and the intermediate values for each round. Hovering over a bit will highlight the bit connected to it.

16-bit Feistel Network
Input x:
0
0
0
0
0
0
0
0
0
0
1
0
1
0
1
0
= 42
Initial split: L0 | R0
L0
0
0
0
0
0
0
0
0
0
R0
0
0
1
0
1
0
1
0
42
Round 1: L1 = R0, R1 = L0 ⊕ F(R0, k1)
L1
0
0
1
0
1
0
1
0
42
R1
0
1
0
1
1
0
0
0
88
F(R, k) = 88
L ⊕ F = 88
Round 2: L2 = R1, R2 = L1 ⊕ F(R1, k2)
L2
0
1
0
1
1
0
0
0
88
R2
0
1
0
1
1
1
0
0
92
F(R, k) = 118
L ⊕ F = 92
Round 3: L3 = R2, R3 = L2 ⊕ F(R2, k3)
L3
0
1
0
1
1
1
0
0
92
R3
1
0
1
1
0
1
0
1
181
F(R, k) = 237
L ⊕ F = 181
Round 4: L4 = R3, R4 = L3 ⊕ F(R3, k4)
L4
1
0
1
1
0
1
0
1
181
R4
0
1
0
1
1
1
1
0
94
F(R, k) = 2
L ⊕ F = 94
Output:
1
0
1
1
0
1
0
1
0
1
0
1
1
1
1
0
= 46430

The general idea in a Feistel Network is that if a function 
𝑦
=
𝑓
(
𝑥
)
 has an inverse function 
𝑔
(
𝑦
)
 such that 
𝑔
(
𝑓
(
𝑥
)
)
=
𝑥
, then 
𝑓
(
𝑥
)
 is injective, meaning that every input 
𝑥
 maps to a different 
𝑦
 (otherwise it cannot be consistently inverted).

##### 16-bit Feistel Network

Input x:
0
0
0
0
0
0
0
0
0
0
1
0
1
0
1
0
= 42

Initial split: L0 | R0
L0
0
0
0
0
0
0
0
0
0
R0
0
0
1
0
1
0
1
0
42
Round 1: L1 = R0, R1 = L0 ⊕ F(R0, k1)
L1
0
0
1
0
1
0
1
0
42
R1
0
1
0
1
1
0
0
0
88
F(R, k) = 88
L ⊕ F = 88
Round 2: L2 = R1, R2 = L1 ⊕ F(R1, k2)
L2
0
1
0
1
1
0
0
0
88
R2
0
1
0
1
1
1
0
0
92
F(R, k) = 118
L ⊕ F = 92
Round 3: L3 = R2, R3 = L2 ⊕ F(R2, k3)
L3
0
1
0
1
1
1
0
0
92
R3
1
0
1
1
0
1
0
1
181
F(R, k) = 237
L ⊕ F = 181
Round 4: L4 = R3, R4 = L3 ⊕ F(R3, k4)
L4
1
0
1
1
0
1
0
1
181
R4
0
1
0
1
1
1
1
0
94
F(R, k) = 2
L ⊕ F = 94

Output:
1
0
1
1
0
1
0
1
0
1
0
1
1
1
1
0
= 46430

#### How a Feistel Network works

First, some basic definitions:

The set 
𝐵
𝑛
 contains all the positive integers of 
𝑛
 bits, i.e. 
𝐵
𝑛
=
{
0
,
1
,
⋯
 
,
2
𝑛
−
1
}
.
Consider an input 
𝑥
∈
𝐵
2
𝑛
.
Define a “round-function” 
ℎ
=
𝐹
(
𝑣
,
𝑘
)
 that takes a value 
𝑣
∈
𝐵
𝑛
 and does a pseudorandom mapping to the same domain 
ℎ
∈
𝐵
𝑛
 using a key 
𝑘
. Note that this function does not need to be invertible or injective. Often, a hashing function is used (gfc uses Speck).

Then, to compute the Feistel Network:

Split 
𝑥
 into two halves, a left (
𝐿
0
∈
𝐵
𝑛
) and right side (
𝑅
0
∈
𝐵
𝑛
), i.e. its upper and lower bits.
Then apply the round function on the right bits and XOR it with the left bits. This generates a new set of left and right bits, which are then swapped. 
𝐿
1
=
𝑅
0
,
𝑅
1
=
𝐿
0
⊕
𝐹
(
𝑅
0
,
𝑘
1
)
.

This continues for a few more rounds. The more rounds, the more uniform a shuffle one gets. 5 rounds are plenty to get a really good shuffle for a non-cryptographic setting. 8-16 rounds are typically used in a cryptographic setting.

The magic in the Feistel network is that given any round function, even if it’s pseudorandom and non-invertible, the Feistel network itself is still invertible, which is what gives it the bijective property and makes it a great solution for shuffling.

### Data layouts for zero-overhead and zero-copy reads

Now that we have established how to do shuffle(i, seed), the final piece of the puzzle is how to implement dataset[i] . There are two criteria here when reading dataset[i]:

We should only read the bytes corresponding to that observation. If we have to read more, that’s wasted resources.
Our format should “speak NumPy” natively. If we have to decode our storage format into numpy, then we have to copy data and compute the reformatting. That is overhead we would like to avoid. Once the format is NumPy, we can use e.g. torch.from_numpy() to make it PyTorch compatible without copying data.

On the other hand, because we are optimizing for an HPC system, there are some affordances we can make. Specifically distributed file systems, like Lustre or Oracle’s File Storage Service, are often optimized for random reads, as long as the reads are not too small (e.g 4KB for FSS  ). Additionally, the bandwidth and disk availability is often great enough to not require compression.

#### Structured NumPy arrays

It’s often wise to start with the most constraining requirement when considering solutions. In this case, “speak NumPy” is by far the hardest constraint. Therefore, before describing the actual data format, it’s worth first understanding numpy-structured-arrays and its binary format.

The most well-known use of NumPy dtypes is probably np.array([1,2,3], dtype=np.int16). Here NumPy allocates 2 bytes (16 bits) to each integer (we are glossing over endian-ordering here), and then stores them in sequence. Such that if you ask for the value at index i, it can calculate the data start position as 2 * i and then read the next 2 bytes. However, what about more complex data structures, what if we wanted to store pairs of integers but one is 16-bit, and the other is 32-bits (for example tokens and per-token concepts). Well, NumPy has an answer for this called structured arrays.

NumPy structured arrays allows us to define our own dtype:

concept_pair_dtype = np.dtype([
    ('token', np.uint32),
    ('concept', np.uint16)
])
array = np.array([(151, 1), (213, 6), (726, 3)],
                 dtype=concept_pair_dtype)
print(array[0]['token']) # 151

This works even for more complex structures, like nested structures or fixed-sized matrices, as long as the amount of bytes stored in each structured element remains fixed. NumPy even has a dtype.itemsize API for getting the number of bytes used (e.g. concept_pair.itemsize == 6). This means that for basic vectors of structured elements, we can compute the start position as index * dtype.itemsize and read dtype.itemsize bytes. Or if we wish to read 4096 consecutive elements (e.g. tokens and token-wise concepts), we can read 4096 * dtype.itemsize bytes.

Operating systems have a specific API for this, which is generally called seek .

#### Metadata on token-spans

Using structured NumPy arrays gives a neat solution to storing and loading token-streams and extra fixed-sized token-aligned metadata. However, what happens when we want to attach metadata to a token span (e.g. concepts for a chunk of tokens or a document id) and the size of the metadata isn’t fixed? How do we know where to read from, and how do we know what metadata relates to each token?

Relating metadata to each token is fairly straightforward; we will simply give each metadata a sequential id and store it as a field in the token-stream’s structured dtype. For example, np.dtype([('token', np.uint32), ('metadata_id', np.uint32)]). If multiple tokens have the same metadata-id, the same metadata belongs to all of those tokens.

To then store the actual metadata, we will use two additional files, an index file and a data file. The data file simply stores the serialized metadata sequentially. To serialize the metadata, one could use pickle.dumps for arbitrary documents or array.tobytes() for NumPy arrays. In our implementation, we leave the serialization and deserialization entirely user-defined, such that users can choose the format themselves .

Each serialization then generates a varying number of bytes, and each serialization is then stored next to each other on disk. An index file is then used to note the start position of each serialized metadata. This index file is just another NumPy array, so we can look up the sequential metadata ID in this index array, to then get the serialized metadata’s read position.

Code
Reading metadata using metadata IDs
▾

Mode:
stream-with-metadata
documents
stream
Observation index:
Window size:

Stream with metadata: Each observation contains both a span of tokens and metadata associated with that span. Each token_id is 16-bit and is paired with an 8-bit metadata_id (a pair is 3 bytes, size=3). To facilitate this, three files are used: the token stream, a metadata index, and serialized metadata. Select an observation to see how the bytes line up across those files.

The read slice for observation i can be calculated using [size*i:size*(i+window_size)].

stream.bin — token stream (metadata_id + token_id)
0
The
00
01
00
0
Sun
00
02
00
0
is
00
03
00
0
a
00
04
00
0
very
00
05
00
0
large
00
06
00
0
hot
00
07
00
0
ball
00
08
00
0
of
00
09
00
0
glowing
00
0A
00
0
gas.
00
0B
00
0
<eos>
00
11
00
1
A
01
0C
00
1
horse
01
0D
00
1
is
01
03
00
1
a
01
04
00
1
large
01
06
00
1
four
01
0E
00
1
legged
01
0F
00
1
animal.
01
10
00
1
<eos>
01
11
00

Using the metadata_id we can lookup the byte offsets in metadata.index. It's simply index[metadata_id:metadata_id+1] per metadata_id.

metadata.index — byte offsets (16-bit each)
0
00
00
6
06
00
12
0C
00

index[metadata_id:metadata_id+1] gives the start/end byte offsets into metadata.bin

metadata.bin — metadata content (any format, but here is 16-bit concept IDs)
Doc 0 (bytes 0–5):
Astronomical object
00
00
Energy source
01
00
High temperature
02
00
Doc 1 (bytes 6–11):
Mammal
00
00
Large body size
01
00
Quadruped
02
00
Selected observation
Metadata ID (8-bit)
Token ID (16-bit)
Index byte offset (16-bit)
Hover bytes in stream.bin to change the observation window

##### stream.bin — token stream (metadata_id + token_id)

0
The
00
01
00
0
Sun
00
02
00
0
is
00
03
00
0
a
00
04
00
0
very
00
05
00
0
large
00
06
00
0
hot
00
07
00
0
ball
00
08
00
0
of
00
09
00
0
glowing
00
0A
00
0
gas.
00
0B
00
0
<eos>
00
11
00
1
A
01
0C
00
1
horse
01
0D
00
1
is
01
03
00
1
a
01
04
00
1
large
01
06
00
1
four
01
0E
00
1
legged
01
0F
00
1
animal.
01
10
00
1
<eos>
01
11
00

Using the metadata_id we can lookup the byte offsets in metadata.index. It's simply index[metadata_id:metadata_id+1] per metadata_id.

##### metadata.index — byte offsets (16-bit each)

0
00
00
6
06
00
12
0C
00

index[metadata_id:metadata_id+1] gives the start/end byte offsets into metadata.bin

##### metadata.bin — metadata content (any format, but here is 16-bit concept IDs)

Doc 0 (bytes 0–5):
Astronomical object
00
00
Energy source
01
00
High temperature
02
00
Doc 1 (bytes 6–11):
Mammal
00
00
Large body size
01
00
Quadruped
02
00

Selected observation
Metadata ID (8-bit)
Token ID (16-bit)
Index byte offset (16-bit)
Hover bytes in stream.bin to change the observation window

#### Parallel writing using data sharding

If it was sufficient to just write all the data sequentially, the above data format is all we would need. However, preprocessing and writing trillions of tokens takes time, so ideally we would like to be able to do it in parallel. Additionally, large datasets are often composed of subsets from different sources, so there is a benefit in being able to combine data without having to re-encode everything.

The solution to this is to use sharding, where arrays are split into multiple files. This allows us to write each shard independently (e.g. in parallel), and then later treat all shards as one big array. In many other dataloaders, sharding is also used for data-transfer and shuffling, such that shards are distributed to each node and then the shard is shuffled locally. However, that is not the case for our dataloader. Entire shards are not transferred, only the data for the requested observation, and the shuffling is global and has no connection with sharding. During reading, our dataloader provides no functional difference between using shards and not using shards.

To know which shard to read from, we simply need to know the size of all token-stream shards. The size is just metadata (os.path.getsize in Python) and doesn’t require reading any of the files’ content. It does take a bit of time at startup, but compared to transferring entire shards or shuffling large arrays, it’s nothing. Once we know the size of each shard, we can compute the cumulative sum and use binary search to get the shard index.

# [124MB, 12MB, 51MB]
file_sizes = [124_000_000, 12_000_000, 51_000_000]
# [124_000_000, 136_000_000, 187_000_000]
lookup_index = np.cumsum(file_sizes)
shard = np.searchsorted(lookup_index, index * dtype.itemsize, side='right')

For our metadata, we then simply make the metadata-ids shard-local. So once we know the stream data’s shard, we also know the metadata’s shard. This also means we can get away with using a uint32 datatype for the metadata ID. That supports 4 million metadata-documents, which is not enough for the entire dataset but is enough for each shard. The alternative would be to use uint64 to store the global metadata-document index. However, as a copy of this id needs to co-exist for every token, using uint64 rather than uint32 increases the storage size of 1 trillion tokens from 8TB to 12TB. So, using local metadata IDs and limiting each shard to 4 million metadata, we can save a lot of storage, which also saves bandwidth.

As a final detail, some observations may require us to read from two files (or more if the shards are really small or the context-window is very large). However, we are able to precompute exactly which files to read from and how many bytes, so we can do multiple reads in parallel.

#### Just stream-data and just document-data

With the metadata IDs in the token-streams and the index and serialized-data file, this storage format is able to accommodate our token-concept data structures as well as our performance criteria.

Of course, there are cases when all of this complexity isn’t needed. For example, if a user just wants a token-stream or if a user just wants document-data (no concatenation). Our format is able to accommodate these simpler variations. When using just token-stream, we just remove the metadata ID from the structured NumPy array and avoid creating the metadata files. In the document-data case, we use the metadata ID for the document index, and use the size of the index-files to get the number of documents per shard and thus compute the shard-index (again using binary-search on the cumulative sum).

### From theory to practice: GIL-free index calculations, combined syscalls, and POSIX’s pread

Online sampling algorithms and NumPy’s efficient data formats are unfortunately not enough to get peak performance. The implementation details also matter a lot. For example, python itself is slow and doing many tiny read operations is also slow. Optimizing these aspects improves throughput by more than 1000 times, and is what makes the difference between a theoretically solid implementation and a practical implementation.

Pread syscalls

Use pread instead of seek. Pread is a POSIX feature (e.g. MacOS, Linux) and allows doing a range-read with one syscall.

Numba JIT

Compile NumPy-based Python code and detach it from the GIL, so multiple reads can run in parallel when using multithreading in Python.

Combine reads

Metadata reads are often placed consecutively, so all metadata reads for a context window can be combined into two reads: an index read and content read.

Throughput (batches/second)
45 batch/s
Baseline
6508 batch/s
Selected
0
7k batch/s
Performance impact of pread, Numba JIT, and combined metadata reads. Toggle each optimization to see its effect on throughput. Measurements were made on an AMD EPYC 7J13 using 12 CPU cores, 40GB of DDR4, and a 660 MB/sec local block storage. We didn’t use a networked disk for this benchmark, as external caching and buffering distorts throughput measurements.

##### Throughput (batches/second)

45 batch/s
Baseline
6508 batch/s
Selected
0
7k batch/s

#### GIL-free index calculations with Numba JIT

When reading the stream data, for example 4096 tokens, we need to process the metadata IDs to understand which metadata documents to read and which tokens they correspond to. This is further complicated by reading multiple shards. We refer to this as index calculations. Overall, index calculations are a lot of loops and checks, something which Python is very slow at, and a slow dataloader blocks the model training.

Normally, this would be solved by using multiprocessing. However, multiprocessing is also slow because it requires serializing and copying data and sending it over an IPC (inter-process communication) channel. As we already established, serializing, copying data, and deserializing is an overhead. To avoid this overhead, we use threads, as threads allow us to share memory. However, threads in Python have the disadvantage that only one python-statement can run at the same time, due to the GIL (global interpreter lock). That means that even though the index calculations happen in a different thread than the main training loop, it will still slow down training. However, there is a loophole. The GIL is only relevant for python-statement, or more precisely, when the interpreter is involved. For non-python native code, we can free the GIL to run the training loop rather than doing index calculations. To do this, we use Numba, a tool for compiling Python and NumPy to native code. Compiling to native code speeds up computations massively. But importantly, Numba also has a no-GIL option, which ensures that the calculations run free of the GIL.

To get Numba to understand our data structures, for example, the stride and positions of each stream-file read request, we found it to be most performant to again use NumPy’s structured-arrays, as Numba has built-in support for these. However, this time they are used as datastructures for the runtime index calculations, not the data itself. When doing all of these optimizations, the code does end up looking a bit funky. However, once you get used to it, it’s fairly straightforward.

Code
Using Numba with structured arrays
▾

#### Combining reads and syscalls

In addition to slow index calculations, the other performance killer is doing many small reads, as each read needs to communicate with the operating system (syscall), which is slow. Each read also needs to request from the networked file system, which is also slow. The token-stream reads are usually fine, as 4096 tokens is 32KB, which is a reasonable size for a parallel I/O networked filesystem. However, the metadata are much worse. The index lookup is just 16 bytes, and the metadata themselves are typically 160 bytes in our case. Those reads are too tiny to be performant.

However, we can drastically optimize away these small reads. Because the metadata IDs are consecutive, we can usually combine all the metadata lookups from 4096 tokens into just one index-read and one data-read. Simply take the smallest and largest metadata ID from the 4096 tokens, and read that entire part. This will provide all of the data positions for the metadata. Then take the first and last data-positions, and read all of the metadata content in between. Using Python’s memoryview, we can then unpack the result from the combined read-instruction into multiple buffers without copying the data. The unpack code looks like this:

def _unpack_data(unpack_info: Vector[np.void],
                 datas: Sequence[bytearray]) -> Sequence[memoryview]:
    data_views = [memoryview(data) for data in datas]
    return [
        data_views[request][start:end]
        for request, start, end in zip(unpack_info['request'].tolist(),
                                       unpack_info['start'].tolist(),
                                       unpack_info['end'].tolist(),
                                       strict=True)
    ]

#### POSIX’s preads and other small tricks

Another frequent syscall we can remove is the seek operation. POSIX systems (e.g. Mac and Linux) have a feature that combines the seek and read, called pread. Its API is data = os.pread(fd, length, offset) .

Another trick we found is that PyTorch expects writeable data. However, fp.read and os.pread gives read-only buffers. The typical solution is to copy the read-only buffer into a writable buffer. However, there is a better way. Because we know exactly how much data to read, we can preallocate a writable buffer and read directly into this writable buffer using os.preadv. The code looks like this:

def read(self, offset: int, size: int) -> bytearray:
    content = bytearray(size)
    bytesread = os.preadv(self.fd, (content, ), offset)
    assert bytesread == size
    return content

There are many more small tricks, which we didn’t spend time on benchmarking. For example, on Linux, we can instruct the operating system that the reads are entirely random, such it doesn’t try to read ahead and cache the following data (typically smart for sequential reads, but not for random reads). In Python, one can use os.posix_fadvise(fd, 0, 0, os.POSIX_FADV_RANDOM).

## Conclusion

It’s a fairly big endeavor to make a dataloader for training at scale, as there are many technical and practical considerations and ensuring everything works requires extensive testing. However, it can be worthwhile. Not only is it important for training speed, but global shuffling, consistent checkpoints, and reliable behavior is important for the model’s accuracy as well.

At Guide Labs we have used this dataloader extensively. It has been used for pre, mid, and post-training of Steerling, an 8B interpretable language model where we incorporate concept annotations during training. It has been used to train PRISM, an interpretable language model for identifying relevant training data. Training either of these models without a highly flexible and efficient dataloader would have been impossible.

To help others achieve the same benefits, we plan on open-sourcing the dataloader in the coming months, so sign up to our mailing list to get notified when it will be released.

While we haven’t used the dataloader to train on images, video, and multi-modal data yet, its general design should allow for such use cases and we look forward to see how people will use it.

const i=`
        <style>
            :host {
                color: #62748e;
            }

            .title {
                font-weight: 600;
            }

            li {
                margin-bottom: 6px;
                font-size: 14px;
            }
        </style>
        <span class="title">Footnotes</span>
    `;class l extends HTMLElement{connectedCallback(){document.readyState==="loading"?document.addEventListener("DOMContentLoaded",()=>{this.init()}):this.init()}init(){const t=this.attachShadow({mode:"open"});t.innerHTML=i;const e=document.createElement("ol");[...document.querySelectorAll("gl-footnote")].forEach((o,c)=>{const n=document.createElement("div");n.innerHTML=`
                    <li>
                        <span>
                            ${o.innerHTML}
                            <a href="#${o.id}">[↵]</a>
                        </span>
                    </li>
                `,e.append(n)}),t.appendChild(e)}}customElements.define("gl-footnote-list",l);

## Guide Labs

## Guide Labs
