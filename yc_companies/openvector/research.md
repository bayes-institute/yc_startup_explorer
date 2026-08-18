# Research: Seeing More with Less | OpenVector

**URL:** https://openvector.com/research
**Description:** OpenVector's edge vision runs on foveation: full scene understanding from ~3% of the pixels, cutting bandwidth 5–10× and latency so high-resolution vision runs on the edge. The research behind it.

---

## Seeing more with less.

A camera video stream is millions of pixels a second, more than any vision-language model can ingest in real time. OpenVector reads it the way human eyes do, high resolution on the spot that matters and coarse everywhere else: full scene understanding from a fraction of the pixels.

CVPR 2025 · SPOTLIGHT
read white paper

### Interactive foveation demo

EDGE STREAM
sub-sampler · live

move your cursor, or use arrow keys, to move where the model looks

4.0%
pixels sampled
51 kB / 1.28 MB
sent per frame
25×
less data per frame
unchanged
model output
pixel budget
show full frame

### Cameras and AI should already solve this. They don’t.

A high-resolution camera produces frames bigger than any model can read in real time. Every workaround still ships the entire frame first, then works out which parts were worth looking at.

01
Frames are huge

A high-resolution frame is tens of megapixels. Foundation vision models cap out far below that, and they were tuned for benchmark accuracy, not real-time latency.

02
Chunk-and-stitch is expensive

Splitting the image into patches, processing each, then reassembling multiplies compute and latency, and still needs the full image in hand.

03
Compression still ships everything

Token merging coarsens similar regions but transmits the whole frame first. Every pixel it processes is latency spent before the model has looked at anything.

#### Frames are huge

A high-resolution frame is tens of megapixels. Foundation vision models cap out far below that, and they were tuned for benchmark accuracy, not real-time latency.

#### Chunk-and-stitch is expensive

Splitting the image into patches, processing each, then reassembling multiplies compute and latency, and still needs the full image in hand.

#### Compression still ships everything

Token merging coarsens similar regions but transmits the whole frame first. Every pixel it processes is latency spent before the model has looked at anything.

### Humans don’t waste pixels.

Your eye captures fine detail only at the center of your gaze and reads the periphery coarsely, roughly 3% of a full-resolution image, then moves the fovea to whatever matters next. So instead of shrinking the image, we taught the model where to look.

A lightweight sub-sampler sits between the camera and the vision model, selecting only the regions worth full detail. The model’s attention feeds back to steer the next fixation. The loop stays fast because it never touches most of the frame.

camera
→
sub-sampler
→
vision model
↶
attention steers the next fixation

### Publications

CVPR 2025 · SPOTLIGHT

Seeing More with Less: Human-like Representations in Vision Models

Andrey Gizdov, Shimon Ullman, Daniel Harari

read the paper

#### Seeing More with Less: Human-like Representations in Vision Models

Andrey Gizdov, Shimon Ullman, Daniel Harari

### Same accuracy. Less bandwidth, lower latency.

Foveated sampling is task-agnostic and needs no retraining. It drops in front of models like BLIP‑2, LLaVA, and ViLT and keeps their answers while cutting the pixels that cross the wire and the pixels the model has to process, so bandwidth and latency both drop.

~3%
of the pixels retain roughly 80% of full-frame performance
5–10×
less bandwidth for IoT cameras, body cams, and wearables
45 kB
a 720p frame at a 3% budget, down from 1.3 MB
+2–3%
accuracy on visual QA and detection at that same budget

Small enough to stream intelligible frames at 45 kbit/s inside a 70 kbit/s link, so the model runs on the camera and answers without the round trip to a server.

### Put edge vision on your cameras.

See the sub-sampler run on a live feed and understand what OpenVector reads, on the hardware you already have.
