# Instance — rollout verifier

**URL:** https://demo.instancelabs.ai/?live=ae17bf19

---

## Point a camera at a task attempt.Get a verdict in seconds.

Our fine-tuned model judges each attempt pass / fail, breaks the video
       into grounded subtasks with live captions, and splits one long video into its
       separate rollout attempts.

Benchmark · beats Claude Opus 4.8 on 8 / 8 datasets
      
        
          
            Model
            RRBRoboMeterRoboArenaCosmos3
            ur5failbdv2failrlbenchRoboMIND
            Macro
          
          
            
              Ours
              0.730.660.560.98
              0.710.890.750.77
              0.76
            
            
              Claude Opus 4.8
              0.600.630.510.58
              0.230.630.380.66
              0.53
            
          
        
      
      
        
          Ourslocal · free
          
          2.0 s
        
        
          Opus 4.8API · paid
          
          5.2 s
        
      
      Success-class F1 across 8 held-out test sets; Claude Opus 4.8 judged
         zero-shot on the same 8 frames. Latency is per rollout, measured end-to-end.
         Ours runs on one local GPU with no per-call cost.

Record live
      Upload clips
      Split a session
      API

Scan with your phone to open the recorder. Describe the task there,
          film each attempt, and every take lands on this page within seconds —
          judged yes / no by our model the moment it ends.
          
          new session

Everything this page does is also plain HTTP — POST a task
           description and a video, get the verdict back. No SDK needed. A verdict is
           always "success", "failure", or null
           (the model gave no parseable answer).

        verify one clip — curl
        copycurl -s -X POST https://demo.instancelabs.ai/v1/verify \
  -F task="Fold the towel" \
  -F file=@rollout.mp4
# -> {"task":"Fold the towel","name":"rollout.mp4","verdict":"success","error":null}

        verify one clip — python
        copyimport requests

with open("rollout.mp4", "rb") as f:
    r = requests.post("https://demo.instancelabs.ai/v1/verify",
                      data={"task": "Fold the towel"},
                      files={"file": ("rollout.mp4", f, "video/mp4")},
                      timeout=180)
print(r.json()["verdict"])   # "success" | "failure" | None

        many clips — async batch
        Start a batch, poll until status is done. Use
           mode=multi when one video holds several sequential attempts —
           each comes back as its own timestamped rollout verdict.
        copy# start (repeat -F files= per video; add -F mode=multi to auto-split sessions)
curl -s -X POST https://demo.instancelabs.ai/v1/batch \
  -F task="Fold the towel" -F files=@a.mp4 -F files=@b.mp4
# -> {"batch_id":"job_4f37...","total":2,"status":"running"}

# poll
curl -s https://demo.instancelabs.ai/v1/batch/job_4f37...
# -> {"status":"done","results":[{"name":"a.mp4","verdict":"success"}, ...]}

        Videos are sampled to frames stills (8–32, default 8) before
           judging. Full interactive reference at /docs. Lowest-latency
           path: sample frames client-side and POST /v1/verify_frames
           (~200 KB instead of the whole video) — live demo at /fast.

##### verify one clip — curl

copycurl -s -X POST https://demo.instancelabs.ai/v1/verify \
  -F task="Fold the towel" \
  -F file=@rollout.mp4
# -> {"task":"Fold the towel","name":"rollout.mp4","verdict":"success","error":null}

##### verify one clip — python

copyimport requests

with open("rollout.mp4", "rb") as f:
    r = requests.post("https://demo.instancelabs.ai/v1/verify",
                      data={"task": "Fold the towel"},
                      files={"file": ("rollout.mp4", f, "video/mp4")},
                      timeout=180)
print(r.json()["verdict"])   # "success" | "failure" | None

##### many clips — async batch

Start a batch, poll until status is done. Use
           mode=multi when one video holds several sequential attempts —
           each comes back as its own timestamped rollout verdict.

copy# start (repeat -F files= per video; add -F mode=multi to auto-split sessions)
curl -s -X POST https://demo.instancelabs.ai/v1/batch \
  -F task="Fold the towel" -F files=@a.mp4 -F files=@b.mp4
# -> {"batch_id":"job_4f37...","total":2,"status":"running"}

# poll
curl -s https://demo.instancelabs.ai/v1/batch/job_4f37...
# -> {"status":"done","results":[{"name":"a.mp4","verdict":"success"}, ...]}

Videos are sampled to frames stills (8–32, default 8) before
           judging. Full interactive reference at /docs. Lowest-latency
           path: sample frames client-side and POST /v1/verify_frames
           (~200 KB instead of the whole video) — live demo at /fast.
