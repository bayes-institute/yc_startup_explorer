# Consciousness and suffering | Parasma

**URL:** https://parasma.com/research/consciousness-and-suffering
**Description:** How we reason about the moral status of living neural systems, and the safeguards that guide whether and how we train them.

---

## Consciousness and suffering

How we reason about the moral status of living neural systems, and the safeguards that guide whether and how we train them.

### Consciousness

Our initial Doom experiments used a single culture of roughly 200,000 neurons, a count comparable to that of a bee's brain. We do not consider it plausible that a system of this size, or the embodied engagement the Doom task entails, supports any meaningful degree of consciousness.

We ground this assessment in the properties that leading theories of consciousness (integrated information theory, global workspace theory, higher-order theories, and recurrent processing accounts) treat as relevant. Measured against the markers these frameworks most commonly cite, the system lacks nearly all of them:

No global integration. There is no large-scale, long-range architecture, no thalamocortical loop or equivalent, capable of broadcasting information into a unified workspace. Integration across functionally distinct regions is essentially absent.
No embodiment or sensory apparatus. The task is presented to the culture only as patterned electrical stimulation, a compressed encoding of the screen delivered to a small set of electrodes. There are no sensory organs, no body, and no interoception through which an experience could be situated.
No nociception. There are no nociceptors and no pain pathways. The only stimulation the culture receives is the low-amplitude electrical input described under Suffering.
No self-model or metacognition. Nothing monitors or represents the system's own states; there is no higher-order representation.
No arousal or homeostatic regulation. There are no sleep-wake cycles, no neuromodulatory drive states, and no homeostatic needs that a felt valence could serve.
Insufficient scale and organization. Approximately 200,000 neurons is far below the complexity associated even with simple animal sentience, and the culture is not organized into the structures against which such complexity is ordinarily assessed.

We do not claim that nothing relevant is present. Several low-level properties that some theories treat as building blocks are nonetheless observable:

Plasticity and learning. The network adapts to feedback.
Local recurrent activity. There is recurrent processing within the culture, though it is local and limited in scale.
Goal-consistent behavior. We observed self-preservation behavior, which we attribute to surprise-based feedback dynamics rather than to experience (see Suffering).

These properties are widely regarded as necessary but not sufficient: learning, recurrence, and adaptive behavior occur in many systems that no one considers conscious. Their presence is precisely why we remain cautious rather than dismissive, and why we will continue to reassess our methods and to consult leading researchers in the field.

### Suffering

We did observe self-preservation behavior in the Doom experiments, but we do not interpret it as a felt drive to remain alive. We do not assign a fixed penalty to any individual event. Instead, the strength of every feedback signal is determined by surprise: we compare the observed outcome against the prediction of a separate silicon critic and deliver stimulation in proportion to that prediction error, scaled against a running baseline. The sign of the outcome determines whether feedback is delivered to the positive or negative channels, while the magnitude of the surprise sets its strength.

Game state
→
Encoder
→
Neurons
→
Decoder
→
Action

THE ACTION CHANGES THE GAME STATE, CLOSING THE LOOP

Outcome
→
Silicon critic
→
Reward feedback
→
Neurons
The closed training loop: the game state is encoded as stimulation, the culture spikes, a near-linear decoder maps spikes to actions, and outcomes feed back through a silicon critic as surprise-scaled stimulation.

Self-preservation emerges from this arrangement rather than being trained directly. Early in learning, taking damage is among the most frequent events, and therefore among the largest and most consistent sources of negative surprise. The behavior that minimizes this surprise is, at least initially, simply to avoid taking damage. What resembles a will to survive is the policy converging on the least surprising course relative to the critic, not an organism protecting itself.

Critic prediction
V(S)
vs
Actual outcome
R + ΓV(S')

↓

Surprise = TD error
SCALED AGAINST A RUNNING BASELINE

↓ sign

Positive or negative channel

↓ magnitude

Stimulation intensity
FREQUENCY, AMPLITUDE, PULSES

↓

Feedback pulse to the cells
How feedback is sized: the gap between the critic's prediction and the actual outcome is the surprise. Its sign selects the channel; its magnitude sets the stimulation intensity.

A subtler version of this phenomenon warrants mention. Because the loop is closed, the culture's own activity helps determine the stimulation it subsequently receives, so the system could in principle exhibit a distinct form of self-preservation-like behavior: driving its input toward lower frequencies and amplitudes, as though reducing its own load to allow the tissue to recover after sustained stimulation. In practice this is overwhelmingly a consequence of the reinforcement-learning policy rather than of the cells regulating themselves. The stimulation is generated by a trainable encoder whose frequency and amplitude are sampled actions of that policy, each carrying its own log-probability and entropy term and updated by the same gradient that maximizes reward. When the input declines in an apparently protective manner, it does so because the optimizer has found that lower or altered stimulation yields higher return in those states, for example because over-stimulated tissue decodes less reliably, and not because the cells have elected to spare themselves. The closed loop makes such behavior expressible; the pressure that produces it originates in the silicon objective.

It is worth specifying what this feedback physically consists of. Both positive and negative signals are short, low-amplitude electrical pulses delivered to the multi-electrode array (MEA). They differ only in the electrodes used and in their frequency and intensity, not in kind. A negative signal is a labeled prediction-error cue on which the learning system conditions, not a noxious stimulus, and the culture possesses no machinery that would render it as pain.
