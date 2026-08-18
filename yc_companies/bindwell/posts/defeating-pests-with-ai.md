# Defeating pests with AI models: Our first-principles approach

**URL:** https://bindwell.ai/posts/defeating-pests-with-ai
**Description:** Bindwell research note — AI pesticide discovery, machine learning models for molecular design, and applications to crop protection.

---

### What are pesticides? Why do we care about them?

Pesticides are substances used to control and kill pests. The word ‘pests’ is a very broad one, and as such, pesticides is a ‘catch-all’ term for substances that are used to kill insects and control invasive weeds (herbicides). Pesticides are essential for 98% of all farmlands.

Good! Now that we’ve defined pesticides, let’s move on to why we care about them.

Pesticides are omnipresent in agriculture, and as a result, are a huge part of our food consumption. However, despite decades of research, farmers today are losing the same share of their crops to pests as they did 30 years ago. Pesticide usage has doubled per acre over the last three decades, yet crop losses have remained constant. As pests evolve and develop resistance, farmers are forced to use increasing amounts of pesticides to get the same results, damaging the environment and leading to even more pest resistance. At the same time, agricultural innovation has stagnated, with fewer than 20 new active ingredients approved in the past decade — down from 40 in the decade before that.

### Our Approach

We believe very strongly in the bitter lesson; specifically that ‘general methods that leverage computation are ultimately the most effective, and by a large margin’. Instead of using human knowledge to generate proteins and small molecules on the basis of known or hypothesized properties, we leverage foundational models trained on massive amounts of data. We believe that such models innately capture comprehensive information about the modality that they’re working with.

On the basis of this hypothesis, we’ve built multiple models over the past year. We briefly describe the models and share some benchmarks/in-vitro data collected by our laboratory.

#### Atomwell

Atomwell is our unified, all-atom foundational model that deals with small molecules, proteins and nucleic acids. It’s a 150M parameter model trained on more than 50 billion tokens of FASTA and SMILES sequences. A diffusion language model, we’ve trained it using the D3PM paradigm, which enables the model to predict “clean” tokens given a timestep and a noised sequence.

This architectural choice of diffusion means that Atomwell is not only very good at predicting properties of small molecules and proteins for downstream tasks (via embeddings), but also excellent at conditional generation of proteins/small molecules given a motif/part of a sequence.

Timestep: 100
<MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK>

.diffusion-animation-container {
    background-color: #eefff6;
    padding: 40px 60px;
    border-radius: 10px;
    margin: 2rem auto;
    max-width: 1200px;
  }

  .timestep {
    text-align: center;
    font-size: 18px;
    font-weight: bold;
    margin-bottom: 30px;
    color: #333;
  }

  .sequence {
    font-family: 'Courier New', monospace;
    font-size: 16px;
    text-align: center;
    line-height: 1.8;
    color: #333;
    min-height: 60px;
    display: flex;
    align-items: center;
    justify-content: center;
    word-wrap: break-word;
    overflow-wrap: break-word;
  }

(function() {
    let currentFrame = 0;
    let extendedTimesteps = [];
    let extendedSequences = [];

    const data = {"timesteps":[100,99,98,97,96,95,94,93,92,91,90,89,88,87,86,85,84,83,82,81,80,79,78,77,76,75,74,73,72,71,70,69,68,67,66,65,64,63,62,61,60,59,58,57,56,55,54,53,52,51,50,49,48,47,46,45,44,43,42,41,40,39,38,37,36,35,34,33,32,31,30,29,28,27,26,25,24,23,22,21,20,19,18,17,16,15,14,13,12,11,10,9,8,7,6,5,4,3,2,1,0],"sequences":["<MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK>","<MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> C <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK>","<MASK> <MASK> <MASK> C <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> H <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK>","<MASK> <MASK> <MASK> <MASK> <MASK> [NH+] N <MASK> <MASK> <MASK> <MASK> M <MASK> <MASK> <MASK> ) <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK>","<MASK> <MASK> <MASK> C <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> I <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK>","C <MASK> 1 <MASK> C <MASK> <MASK> ( <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> C <MASK> <MASK> <MASK> <MASK> [nH] <MASK> <MASK> <MASK> I","<MASK> <MASK> <MASK> <MASK> <MASK> <MASK> D <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> C <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK>","<MASK> [C@H] <MASK> <MASK> <MASK> <MASK> C <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> c <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> C <MASK>","<MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> C C <MASK> <MASK> <MASK> <MASK> <MASK> n <MASK> <MASK> <MASK> <MASK> <MASK> F ) <MASK> <MASK>","C <MASK> <MASK> C <MASK> <MASK> <MASK> [NH+] 1 C C <MASK> <MASK> <MASK> <MASK> 2 <MASK> <MASK> c <MASK> <MASK> <MASK> F <MASK> <MASK> F","<MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> K <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> F ) <MASK> <MASK>","C N <MASK> c C <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> = <MASK> <MASK> <MASK> 2 <MASK> <MASK> <MASK> 3 <MASK> <MASK> F ) <MASK> <MASK>","C N <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> c ( = O ) <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> C <MASK>","C N <MASK> C <MASK> C <MASK> <MASK> <MASK> c <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> 2 <MASK> <MASK> <MASK> <MASK> 2","C <MASK> <MASK> G <MASK> D <MASK> <MASK> <MASK> <MASK> s <MASK> <MASK> <MASK> C <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> c <MASK> c <MASK> <MASK>","<MASK> <MASK> ( <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> c <MASK> <MASK> <MASK> <MASK> <MASK> ( <MASK> <MASK> ) <MASK> <MASK> <MASK> <MASK> <MASK> s 2","<MASK> <MASK> <MASK> <MASK> <MASK> c <MASK> <MASK> <MASK> <MASK> <MASK> 1 ) <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> 2 <MASK> <MASK> <MASK> <MASK> 2","C <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> ) <MASK> <MASK> = O <MASK> <MASK> <MASK> <MASK> W C s <MASK> <MASK>","<MASK> <MASK> <MASK> C <MASK> C N ( N <MASK> C <MASK> <MASK> C <MASK> = <MASK> ) <MASK> <MASK> = C <MASK> s <MASK> <MASK>","<MASK> <MASK> C <MASK> <MASK> <MASK> <MASK> ( <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> = <MASK> <MASK> C <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK>","C <MASK> C <MASK> <MASK> <MASK> [C@@H] ( <MASK> 1 <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> ) C <MASK> 2 <MASK> <MASK> c <MASK> 3","<MASK> O C [C@H] <MASK> 2 <MASK> <MASK> [NH+] <MASK> ) N 2 C ( <MASK> O <MASK> C c 2 c c <MASK> <MASK> <MASK>","C <MASK> <MASK> <MASK> 1 2 <MASK> <MASK> <MASK> 1 ) <MASK> <MASK> <MASK> ( = O <MASK> <MASK> <MASK> <MASK> c c s <MASK> 3","D [NH2+] <MASK> C <MASK> <MASK> <MASK> <MASK> <MASK> 1 <MASK> <MASK> <MASK> C ( <MASK> O ) C c 3 c <MASK> <MASK> <MASK> <MASK>","C [NH2+] <MASK> C [C@H] <MASK> C <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> C <MASK> = <MASK> ) <MASK> c <MASK> <MASK> s <MASK> c <MASK>","C <MASK> <MASK> W <MASK> 1 C <MASK> <MASK> A <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> <MASK> C <MASK> 2 <MASK> <MASK> n <MASK> 2","C <MASK> <MASK> <MASK> C <MASK> C N C C <MASK> <MASK> C <MASK> ( <MASK> <MASK> C C c <MASK> c s n s <MASK> )","<MASK> <MASK> [C@H] ( C 1 <MASK> N ( C <MASK> <MASK> C <MASK> <MASK> <MASK> <MASK> ) <MASK> <MASK> 2 c s <MASK> s <MASK> <MASK>","<MASK> C <MASK> ( T <MASK> <MASK> N <MASK> F <MASK> ) <MASK> C <MASK> <MASK> O <MASK> <MASK> <MASK> <MASK> c s n s <MASK> <MASK>","<MASK> C <MASK> ( C 1 C N ( G 1 ) <MASK> <MASK> ( = O <MASK> <MASK> <MASK> <MASK> <MASK> s <MASK> <MASK> <MASK> )","( C <MASK> <MASK> C <MASK> <MASK> <MASK> ( <MASK> 1 ) C <MASK> ( <MASK> O <MASK> c 2 c c s c 2 <MASK> <MASK>","( C ) <MASK> <MASK> <MASK> C <MASK> ( <MASK> <MASK> ) <MASK> <MASK> <MASK> <MASK> <MASK> ) c <MASK> <MASK> c s <MASK> <MASK> <MASK> C","[C@H] <MASK> <MASK> ) [C@] 1 C P [C@@H] ( <MASK> 1 ) N <MASK> <MASK> = <MASK> ) c <MASK> <MASK> <MASK> <MASK> c 2 ) C","<MASK> <MASK> <MASK> <MASK> [C@] <MASK> N <MASK> [C@@H] ( <MASK> 1 ) N C <MASK> = O ) c <MASK> <MASK> <MASK> n <MASK> <MASK> ) <MASK>","<MASK> C C C <MASK> ( C ( [C@@H] ( C <MASK> <MASK> N <MASK> <MASK> <MASK> <MASK> ) c 4 c [nH] <MASK> <MASK> 4 ) C","1 C C C 2 ( <MASK> ( [C@@H] ( C <MASK> ) <MASK> C <MASK> = <MASK> ) <MASK> <MASK> c [nH] n n 4 ) <MASK>","1 <MASK> <MASK> <MASK> <MASK> 3 <MASK> ( <MASK> ( C <MASK> ) N <MASK> <MASK> = O ) c 3 <MASK> <MASK> n n 4 ) <MASK>","<MASK> <MASK> [NH+] 2 C <MASK> [C@@H] ( [C@@H] ( C <MASK> ) <MASK> C <MASK> = O <MASK> c 3 c <MASK> n n <MASK> ) C","<MASK> C <MASK> 2 C <MASK> [C@@H] ( [C@@H] ( C 2 ) N <MASK> <MASK> <MASK> <MASK> ) c 3 c o <MASK> <MASK> 3 <MASK> <MASK>","<MASK> <MASK> [NH+] <MASK> C C [C@@H] ( [C@@H] ( C <MASK> ) N <MASK> ( = O ) c <MASK> c <MASK> <MASK> n <MASK> <MASK> C",") C <MASK> 2 C C [C@@H] <MASK> [C@@H] ( <MASK> 3 ) N <MASK> <MASK> <MASK> O <MASK> c 4 <MASK> <MASK> c n c ) <MASK>",") C [NH+] <MASK> C C <MASK> ( <MASK> ( C 3 <MASK> N C ( <MASK> O ) c 4 c <MASK> <MASK> n c <MASK> <MASK>",") <MASK> <MASK> 1 C <MASK> <MASK> <MASK> <MASK> ( <MASK> 3 ) N C <MASK> = O <MASK> <MASK> <MASK> c c c n c 2 )",") <MASK> [NH+] 1 C <MASK> [C@H] <MASK> [C@H] ( <MASK> 3 <MASK> S <MASK> ( = O ) <MASK> <MASK> <MASK> c <MASK> n c 2 <MASK>",") <MASK> [NH+] 1 C <MASK> [C@H] ( <MASK> <MASK> C 3 ) N <MASK> ( <MASK> O ) c 2 c c <MASK> <MASK> <MASK> 2 C",") C [NH+] 1 C C [C@H] ( [C@H] ( <MASK> <MASK> ) <MASK> C <MASK> <MASK> O ) <MASK> 2 c c c n <MASK> 2 C",") <MASK> [NH+] 1 C C [C@H] ( [C@H] ( <MASK> <MASK> ) <MASK> <MASK> ( <MASK> O ) c 2 c c c n <MASK> 2 C",") <MASK> [NH+] <MASK> C <MASK> [C@H] <MASK> <MASK> <MASK> <MASK> 1 ) <MASK> C ( = O <MASK> c <MASK> c <MASK> c n c 2 C",") H [NH+] <MASK> <MASK> C <MASK> ( [C@H] ( C 1 <MASK> N C ( = O ) c 2 c c <MASK> n <MASK> 2 <MASK>",") C <MASK> <MASK> C C [C@H] ( <MASK> ( C 1 ) <MASK> C <MASK> = O ) c 2 <MASK> c <MASK> n c 2 )",") C [NH+] 1 C C <MASK> ( [C@@H] ( C 1 ) N C ( = <MASK> ) c 2 c <MASK> ( n c <MASK> )",") C [NH+] 1 C <MASK> [C@H] <MASK> [C@@H] ( <MASK> 1 ) N C ( = O ) c 2 c n ( <MASK> c 2 <MASK>",") <MASK> [NH+] 1 C C [C@H] ( <MASK> <MASK> <MASK> <MASK> ) N C ( = O ) c 2 c <MASK> ( n c <MASK> )",") C <MASK> <MASK> C C [C@H] ( <MASK> ( <MASK> 1 ) N C ( <MASK> <MASK> ) c 2 c n ( <MASK> <MASK> 2 )",") <MASK> [NH+] 1 C C [C@H] ( [C@@H] <MASK> C 1 ) N C ( = O ) c 2 c n ( <MASK> <MASK> 2 )",") C [NH+] 1 C C [C@H] ( [C@@H] <MASK> C <MASK> ) N C ( = <MASK> ) <MASK> <MASK> c n ( c n 2 <MASK>",") C <MASK> 1 C <MASK> [C@H] ( [C@@H] ( C 1 ) A C ( = O ) <MASK> 2 c n ( c n 2 )","<MASK> C [NH+] 1 C C [C@H] <MASK> <MASK> <MASK> <MASK> 1 <MASK> N <MASK> ( = <MASK> ) c 2 c <MASK> <MASK> <MASK> n 2 )",") C [NH+] 1 <MASK> C [C@H] ( [C@H] ( C 1 ) <MASK> <MASK> ( = O ) c 2 c <MASK> <MASK> <MASK> n 2 )",") C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C <MASK> = O ) <MASK> 2 c ( c c n 2 )",") C [NH+] 1 <MASK> C [C@H] ( [C@H] ( C 1 ) <MASK> C ( = <MASK> ) c 2 c <MASK> c c n 2 )",") C [NH+] 1 C C [C@H] ( [C@H] <MASK> C 1 ) N C ( = O ) c 2 c n c c n 2 <MASK>","<MASK> <MASK> [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O ) <MASK> 2 c n c c n 2 )","C <MASK> [NH+] 1 C <MASK> [C@H] ( [C@H] ( C 1 ) N C ( = O ) c 2 c n <MASK> <MASK> n <MASK> )","C C [NH+] 1 <MASK> C <MASK> ( <MASK> ( C 1 ) N C ( <MASK> O ) <MASK> 2 c n c c n 2 )","C C [NH+] 1 C C <MASK> ( [C@H] ( C 1 ) <MASK> C ( = O ) c 2 c <MASK> c c n 2 <MASK>","C <MASK> [NH+] 1 C C [C@H] ( [C@H] ( C 1 <MASK> N C ( = O ) c 2 <MASK> n c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C <MASK> ) N C ( <MASK> O ) c 2 c n c c n 2 <MASK>","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O <MASK> c <MASK> c n c c n 2 )","C C [NH+] 1 C C <MASK> ( [C@H] ( C 1 ) N C ( = O ) c 2 c n c c n 2 )","C C [NH+] 1 C C <MASK> ( [C@H] ( C 1 ) N V ( = O ) c 2 c n c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O ) c 2 c n c c <MASK> 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O ) c 2 c n c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O ) c 2 c n c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C <MASK> = O ) c 2 c n c <MASK> n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O ) c 2 <MASK> n c c n 2 )","C C [NH+] 1 C <MASK> [C@H] ( [C@H] ( C 1 ) N C ( <MASK> O <MASK> c 2 c n c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O ) c <MASK> c n c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( M 1 ) N C ( = <MASK> ) c 2 c n <MASK> c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O ) c 2 c n c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) <MASK> C ( = <MASK> ) c 2 c n c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( <MASK> O ) c 2 c <MASK> c <MASK> n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O ) c 2 c n c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O ) c 2 c <MASK> c c n 2 )","C E [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( <MASK> O ) c 2 c c c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O ) c 2 c c c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O ) c 2 c c c c n 2 )","C C [NH+] 1 C C <MASK> ( [C@H] ( C 1 ) N C ( = O ) c 2 c c c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] <MASK> C 1 ) N C ( = O ) c 2 c c c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C <MASK> = O ) c 2 c c c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O ) c 2 c c c c n <MASK> )","C C [NH+] 1 C C [C@H] <MASK> [C@H] ( C 1 ) N C ( = O ) c 2 c c c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 <MASK> N C ( = O ) c 2 c c c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O ) c 2 c c c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O ) c 2 c c c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O ) c 2 c c c c n 2 <MASK>","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O ) c 2 c c c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O ) c 2 c c c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O ) c 2 c c c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O ) c 2 c c c c n 2 )","C C [NH+] 1 C C [C@H] ( [C@H] ( C 1 ) N C ( = O ) c 2 c c c c n 2 )"],"seq_length":26,"num_timesteps":100,"temperature":0.7};

    // Duplicate first frame 10 times (1 second at 10fps)
    for (let i = 0; i < 10; i++) {
      extendedTimesteps.push(data.timesteps[0]);
      extendedSequences.push(data.sequences[0]);
    }

    // Add the rest of the frames
    extendedTimesteps.push(...data.timesteps);
    extendedSequences.push(...data.sequences);

    // Duplicate last frame 50 times (5 seconds at 10fps)
    const lastTimestep = data.timesteps[data.timesteps.length - 1];
    const lastSequence = data.sequences[data.sequences.length - 1];
    for (let i = 0; i < 50; i++) {
      extendedTimesteps.push(lastTimestep);
      extendedSequences.push(lastSequence);
    }

    // Display first frame
    updateDisplay(0);

    // Start animation automatically
    window.setInterval(() => {
      currentFrame++;

      if (currentFrame >= extendedTimesteps.length) {
        currentFrame = 0; // Loop
      }

      updateDisplay(currentFrame);
    }, 100); // 100ms = 10fps

    function updateDisplay(frameIndex) {
      const timestepEl = document.getElementById('diffusion-timestep');
      if (timestepEl) {
        timestepEl.textContent = `Timestep: ${extendedTimesteps[frameIndex]}`;
      }

      const sequenceEl = document.getElementById('diffusion-sequence');
      if (sequenceEl) {
        sequenceEl.textContent = extendedSequences[frameIndex];
      }
    }
  })();

Atomwell is trained using Flash Attention, with sequence packing (concatenating smaller sequences into one large sequence to prevent wastage from <PAD> tokens). We edited the FA implementation of ESM2 to include support for not only sequence packing, but “batched sequence packing”, where the model is able to batch together sequences after concatenating smaller sequences into one.

#### Pairwell

Pairwell is our unified model for protein-protein and protein-ligand binding with state-of-the-art generalized uncertainty quantification. Current protein-ligand binding models generalize poorly across protein and chemical space. Without uncertainty quantification, the model confidently predicts in regimes where it has no training data, producing false leads. With calibrated uncertainty estimates, we know precisely when predictions are unreliable. This guides our experimental strategy: we generate assay data in underrepresented regions where uncertainty is high, systematically expanding the model’s operating range across the full chemical and protein space relevant to pesticide discovery.

Using the embeddings generated from Atomwell and the Pairwell architecture, we were able to find novel small molecules and peptides in-silico targeting Spodoptera Frugiperda, an invasive pest species that causes $10 billion worth of damages each year. We tested our in-silico hits in our lab in Santa Clara, California, and found peptides and small molecules binding with nanomolar affinity to our target.

#### Foldwell

Foldwell is our state-of-the-art protein structure prediction model that runs 4x faster than AlphaFold3. We use it extensively to not only validate our targets and identify binding sites in target proteins, but also to ensure that our designed proteins fold correctly before we commit resources to experimental validation.

The dramatic speedup in Foldwell was achieved through strategic modifications to the diffusion trunk of open-source models such as Boltz. By optimizing the attention mechanisms in the diffusion trunk and implementing more efficient sampling strategies during the denoising steps, we were able to maintain prediction accuracy while dramatically reducing inference time.

### Open Source

We’re huge fans of open source! In the past year, we’ve released PLAPT and APPT, two of our smaller models for predicting binding affinity for proteins and small molecules. Additionally, we’ve also open-sourced their training datasets, making this the biggest data source for protein-protein binding data anywhere. This has enabled multiple researchers to train multiple models of their own.

We’ll also be open-sourcing our findings on best practices for building the most performant language models, including multiple mechanistic interpretability findings for our models.

---
## Images

![Training Loss and Throughput Comparison: Batched MLM vs Packed MLM](images/01_combined_metrics_hnJmDYA7_1A1FUW.webp)
![Atomwell Scaling Laws Analysis](images/02_scaling_laws_analysis_new_Bsph5HB__Z.webp)
![IC50 Plots](images/03_IC50_plots_SEs-c6RU_jKQWX.webp)
