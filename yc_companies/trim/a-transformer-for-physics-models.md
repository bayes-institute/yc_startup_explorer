# A Transformer for Physics Models – Trim: A foundation model for physics.

**URL:** https://trimresearch.com/a-transformer-for-physics-models/
**Description:** A Transformer for Physics Models

---

## A Transformer for Physics Models

Traditional physics solvers are held back by the way computation balloons as you add resolution and dimensions.

Simulating a 64x64 grid requires 4096 operations while a still modest 128x128 grid requires 16,384 operations.

In 3D this problem is even worse as 
64
3
=
262
,
144
 and 
128
3
=
2
,
097
,
152
.

Simulating a meaningfully sized physical system requires massive simplifications and training AI physics models with traditional transformer architecture is only possible with regrettably small grid sizes and time lengths.

The Trim Transformer was built to train generative AI physics models. Its multi-linear attention computes

### Example: Navier-Stokes

Below are some benchmark plots demonstrating model performance and resource usage on the Navier-Stokes dataset from Fourier Neural Operator:

The Trim Transformer achives more than 90% reduction in memory usage compared to a standard PyTorch transformer using softmax attention and 3.5x faster time per epoch while maintaining very similar validation loss. As grid size and sequence length increase these gains become even more drastic.

You can install the Trim Transformer with

pip install trim-transformer

or find it on GitHub.

---
## Images

![mem_use](images/01_mem_use.webp)
![time:epoch](images/02_timeepoch.webp)
![loss](images/03_loss.webp)
