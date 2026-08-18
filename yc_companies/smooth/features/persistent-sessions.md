# Persistent Sessions - Smooth

**URL:** https://docs.smooth.sh/features/persistent-sessions
**Description:** Persist authentication across browser sessions

---

### On this page

How It Works
Example
Learn More

## Persistent Sessions

### ​
How It Works

Create a Profile - Call client.create_profile(profile_id="my-profile") to create a new profile.
Authenticate - Open a session with the profile and navigate to live_url() to log in manually. Your cookies are saved to the profile.
Reuse - In future sessions, pass the same profile_id. The agent uses the stored cookies automatically.

### ​
Example

Python
from smooth import SmoothClient

client = SmoothClient()

# First run: create profile and authenticate
client.create_profile(profile_id="my-account")

with client.session(profile_id="my-account", url="https://example.com") as session:
    print(f"Log in here: {session.live_url()}")
    input("Press Enter after logging in...")

# Future runs: authentication is already saved
with client.session(profile_id="my-account", url="https://example.com") as session:
    session.run_task("Do something that requires login")

### ​
Learn More

Profile API Reference
Create, list, and delete profiles
Scrape Behind Login Walls
Step-by-step guide for authenticated scraping

### Profile API Reference

Create, list, and delete profiles

### Scrape Behind Login Walls

Step-by-step guide for authenticated scraping
