# Laundry Control

**URL:** https://quantstruct.com/app

---

## Connect the machines.

Authorize this server through SmartThings OAuth. Access tokens refresh automatically and stay encrypted at rest.

Development
Personal token
Production
OAuth 2.0

### Personal access token

01Generate a token in SmartThings and name it Robot Laundry Control dev.
              02Grant device read and execute/control permissions.
              03Copy it once, paste it below, then revoke it after testing.

Personal access token
              
                
                Connect
              
              
                Create a SmartThings token ↗
                Encrypted in this browser session.

### SmartThings OAuth 2.0

Your server redirects to SmartThings, receives a one-time authorization code, and stores encrypted access and refresh tokens. The browser never sees either token.

CALLBACK
https://quantstruct.com/app/oauth/callback
Copy
SCOPES
r:devices:$ x:devices:$

REGISTER 01

Connect your SmartThings app

Paste the callback above into the Developer Center, then enter the credentials SmartThings gives you.

Public URL fixed to quantstruct.com/app.

Client ID
Client secret
Save OAuth app
Encrypted in a secure, HttpOnly browser session. Neither credential is returned to page JavaScript.

OAuth app configured
                Client credentials saved
              
              Edit

Register API Access App ↗

#### Connect your SmartThings app

Paste the callback above into the Developer Center, then enter the credentials SmartThings gives you.

Public URL fixed to quantstruct.com/app.

Client ID
Client secret
Save OAuth app
Encrypted in a secure, HttpOnly browser session. Neither credential is returned to page JavaScript.

## Washer + dryer

### Washer

### Dryer

### Recent activity
