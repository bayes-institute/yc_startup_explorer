# Qualitative Case Studies for Assessing Foundation Models — Mecha

**URL:** https://www.mecha-health.ai/blog/Assessing-models-qualitatively
**Description:** Most metrics used to evaluate machine learning models are quantitative, but qualitative assessment is crucial.

---

## Qualitative Case Studies for Assessing Foundation Models

Most metrics used to evaluate machine learning models are quantitative, but qualitative assessment is crucial.

AUTHORS

Ahmed Abdulaal, Hugo Fry, Ayodeji Ijishakin, Nina Montaña Brown

AFFILIATION
Mecha Health
PUBLISHED
November 12, 2025
READING TIME
20 minutes

### Introduction

There are numerous quantitative metrics used to evaluate machine learning models. These metrics provide a numerical assessment of a model's performance on specific tasks. However, they often fail to capture the full spectrum of a model's capabilities and limitations.

In contrast, qualitative assessments can provide deeper insights into a model's behavior, decision-making processes, and potential biases. By examining case studies and real-world applications, researchers can identify strengths and weaknesses that may not be apparent through quantitative metrics alone.

In this article we present several case studies that illustrate various aspects of model performance, and allow for a more nuanced understanding of the current state of radiological foundation models.

### Disclaimer

A small number of case studies are presented here for illustrative purposes. By definition, these case studies cannot be exhaustive and therefore do not represent the full range of model capabilities or limitations. The intention is to highlight specific examples that demonstrate the importance of qualitative assessment in evaluating foundation models.

### Experimental Setup

We focus here on Chest X-Ray (CXR) interpretation, a common and well-studied application of foundation models in radiology. We use two datasets for this analysis. The first dataset is split into a standard train/val/test split. The second dataset is a fully external, held-out test set that was not used during model training and does not derive from the same centres as the first dataset. This external dataset allows us to assess the generalizability of the models to new, unseen data.

Dataset 1
70%
15%
15%
Train
— Used to train Mecha Net XR
Val
— Validation during training
Test
— In-distribution evaluation
Dataset 2
External
100%
External Test
— Case studies source • Different centres

Our system, Mecha Net XR, is trained on the train split of the first dataset. All case study cases are then based on the external test set. We compare Mecha Net XR's performance to several state-of-the-art generalist and radiology-specific models. We also include the report written by a radiologist for each case as a reference standard. For cross-sectional, single study, single series cases, we simply ask the models to generate a structured report in the prompt. For multi-view and/or multi-study imaging, we match the prompt as closely as practicable, given the models' input limitations (see Appendix for full prompt details).

We provide three case studies below.

### Case Studies

Here we present three case studies that highlight different aspects of model performance in chest X-ray interpretation. Each case study includes the model outputs, the radiologist's report, and a discussion of the findings.

#### Case Study 1

A portable chest X-ray for a patient with chest pain. We must comment on bilateral pleural effusions, a PICC line, and mild cardiomegaly.

CASE 1
Chest Pain
Radiologist
Mecha Net XR
Harrison R.1
GPT-5.1
Gemini 3 Pro
RADIOLOGIST REPORT
DX Chest X-Ray Portable

Indication: Chest Pain

Comparison: 05/28/2018

Single view of the chest was obtained. There is a stable small to moderate right and small left pleural effusion. Pulmonary vascularity is within normal limits. Left upper extremity PICC line is in stable position. The heart is mildly enlarged.

IMPRESSION:

No significant change.

Small bilateral pleural effusions are again noted. Left upper cavity PICC line is in stable position.
ANALYSIS

Mecha Net XR correctly identifies bilateral effusions and PICC placement, but misses the mild cardiomegaly. Harrison R.1 hallucinates lung collapse/atelectasis not present in the study, misses the left pleural effusion entirely, and incorrectly reports normal heart size. GPT-5.1 fails most significantly: it misses the bilateral pleural effusions completely, fabricates atelectasis and elevated hemidiaphragm, and misses the cardiomegaly. Gemini 3 Pro misses the left pleural effusion completely, is noncommittal on cardiomegaly, and speculatively raises consolidation/atelectasis not supported by the radiologist's interpretation.

SOURCES:View original GPT-5.1 chat·View original Gemini chat·Harrison R.1 was tested at chat.harrison.ai

#### Case Study 2

Comparing current PA and lateral views against a prior portable study. Can models track interval change in a worsening pleural effusion?

CASE 2
HIV, Abdominal Pain, Pleural Catheter
STUDIES
Current Study
Prior Study
VIEWS
PA
Lateral
Radiologist
Mecha Net XR
Harrison R.1
GPT-5.1
Gemini 3 Pro
RADIOLOGIST REPORT
PA and lateral views of the chest are compared to the prior study. Right chest wall port is again seen with catheter tip in the lower SVC. Right-sided pleural catheter is seen which appears to course in the fissure. Significant amount of right-sided pleural effusion has increased compared to the prior study with fluid also seen within the major fissure. No pneumothorax seen. There is underlying parenchymal opacity as well, potentially atelectasis; however, infiltrate is also possible. Left lung is grossly clear. Cardiac silhouette is enlarged but stable in configuration compared to the prior study. Osseous and soft tissue structures are unremarkable.
ANALYSIS

This multi-view, multi-study case reveals significant limitations in current foundation models. Harrison R.1 failed entirely on this particular set of images with the given prompt. Mecha Net XR identified all key findings including the worsening effusion, both devices, atelectasis, and clear left lung, though it doesn't explicitly mention cardiomegaly (instead noting a "stable" silhouette). GPT-5.1 correctly identifies the interval increase but describes the "mild interstitial prominence" as stable which is contentious as it could be argued this has in fact worsened. Most critically, Gemini 3 Pro gets the temporal comparison backwards, calling the effusion "stable to slightly decreased" when the radiologist clearly states it has "increased", a clinically dangerous error. Gemini correctly describes the "resolution of subcutaneous emphysema", which whilst correct is missed by the human radiologist.

SOURCES:View original GPT-5.1 chat·View original Gemini chat·Harrison R.1 was tested at chat.harrison.ai

#### Case Study 3

An intubated ICU patient with three support devices. Missing an endotracheal tube or nasogastric tube isn't a minor oversight here.

CASE 3
Cough, Intubated ICU Patient
Radiologist
Mecha Net XR
Harrison R.1
GPT-5.1
Gemini 3 Pro
RADIOLOGIST REPORT
Portable Chest

HISTORY: Cough

Findings: Portable view of the chest is submitted. Left subclavian line is noted as is an endotracheal tube and a nasogastric tube. Lung volumes are low with mild basilar atelectasis. Small pleural effusions may be present. No pneumothorax. No acute osseous abnormality.

IMPRESSION: Stable appearance of the chest.
ANALYSIS

This ICU case tests tube/line identification. Mecha Net XR correctly identifies all three support devices, their positions, low lung volumes, atelectasis, and possible small effusions. Harrison R.1 identifies most devices but misses the possible pleural effusions and reports the ETT tip "at the carina." GPT-5.1 correctly notes low lung volumes and atelectasis but misses the ETT and NGT, and overstates effusion size as "moderate to large" versus the radiologist's "small." Gemini 3 Pro misses the ETT and NGT and similarly overstates severity.

SOURCES:View original GPT-5.1 chat·View original Gemini chat·Harrison R.1 was tested at chat.harrison.ai

### Conclusion

These case studies reveal a consistent pattern: state-of-the-art generalist models struggle with fundamental radiological tasks. Missed pleural effusions, fabricated findings, incorrect laterality, and, occasionally, failure to identify support devices like endotracheal tubes.

Mecha Net XR performed well across these examples, closely matching radiologist interpretations in most instances. We're encouraged by these results, though we recognize that three case studies cannot capture the full complexity of clinical practice. Every model, including ours, will have failure modes that only emerge at scale.

The broader lesson here extends beyond any single system. Quantitative benchmarks like AUC scores, F1 metrics, accuracy percentages provide valuable signal but can obscure critical weaknesses. A model might achieve impressive aggregate performance while still hallucinating findings, missing obvious pathology, or getting temporal comparisons backwards.

As foundation models increasingly enter clinical workflows, this kind of rigorous, case-by-case scrutiny becomes essential. The path forward requires both robust quantitative evaluation and careful qualitative analysis that asks not just "how often is the model right?" but "when it is wrong, how wrong is it?" and "what can we do about it?"

Despite the need for careful evaluation and ongoing improvement, it is very clear to us that foundation models will improve patient care by hugely accelerating workflows and reducing diagnostic errors.

If you would like to cite this work, please use the following BibTeX entry:

### Appendix

For Case Study 2, which involves multi-view and multi-study comparisons, we used different prompts depending on each model's input capabilities. Expand the sections below to view the prompts.

APPENDIX
Prompts Used for Case Study 2
Mecha Net XR
Multi-view, Multi-study Structured Prompt
GPT-5.1 / Gemini 3 Pro
Image Upload with Concatenated Context

### Interested in next-generation AI for radiology?

### Continue reading

#### Maps, Misconceptions, and the Making of Modern Foundation Models

A deep dive into foundation models, their training, and blindsides.

#### Mecha Net v0.2 — Reaching Human Performance

Performance update for our Chest X-ray report generation model.

---
## Images

![image](images/08_flow-blocks-mark-v1.svg)
