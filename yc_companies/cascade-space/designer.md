# Cascade Designer - Cascade Space | Cascade Space

**URL:** https://www.cascadespace.com/designer/
**Description:** Complete system for designing your communication system and modeling dynamic performance.

---

## Cascade Designer

Design and simulate your link in minutes. Share your link budgets across your team. Simulate entire trajectories in a single API call. Use vendor-supplied 3D antenna patterns or upload your own.

### CASCADE EDITOR

Drag and drop editor. Choose built-in components, or those provided by 3rd party vendors.

01Library of generic RF components to build your system design. The Catalog tab has commercially available parts from suppliers such as Plane Wave and Orbital Systems.02This is a commercially available antenna from Plane Wave. We have loaded the 3D antenna pattern from the vendor and look up the gain and axial ratio based on user input angles from boresight03This is a transmitter block, representing a source of RF power04Using an attenuator to model cable loss05Using a gain block to model a power amplifier06Simple free-space path loss model using the Friis equation07The Cascade Array, with configurable modes and bands. Pricing displayed for each configuration08Multiple demodulators are available, this one is for CCSDS modes and computes C/N0, Eb/N0, and margin09Results pane has the power level, noise temperature, and C/N0 at the output of every block

### TEAM MANAGEMENT

Delete mission_link_budget_v7_final_final.xlsx. Design your system in one place, and share with everyone on your team.

01Invite members to your team with read only or edit access02Manage team members

### API ACCESS

Create a design checkpoint, then run batch analysis to simulate entire mission trajectories in a single API call.

COPY
import requests
 
# Analyze your trajectory CSV file with a single API call
response = requests.post(
    "https://cascade-api-url/analyze-timeseries",
    headers={"X-API-Key": "<your api key>"},
    files={"file": open("your/trajectory/data.csv", "rb")},
    data={"cascade_checkpoint_uuid": "<your cascade checkpoint uuid>"}
)
 
# Get your results
results_csv = response.text

### POWERED BY OPEN SOURCE

Designer is built on top of spacelink, our open source library for modeling space communications.

spacelink

PYTHON FOR SPACE COMMUNICATIONS

#### spacelink

PYTHON FOR SPACE COMMUNICATIONS

### Schedule Your Demo

---
## Images

![GitHub](images/01_github-logo.svg)
