# Female Invest | How to Talk Money with Your Partner

**URL:** https://www.femaleinvest.com/events/how-to-talk-money-with-your-partner
**Description:** Learn to start healthy conversations about money when you are in a relationship, avoid conflict, and build financial trust together.

---

### Free webinar

## How to Talk Money with Your Partner

## How to Talk Money with Your Partner

Money is emotional - and when you're in a relationship, it's shared. This webinar helps you start healthy conversations, avoid conflict, and build financial trust together.You Will Learn:Conversation starters for key money topicsHow to handle financial differences and power dynamicsTips for building joint plans without losing autonomyThis webinar is for… couples or individuals preparing for serious money talks, shared goals, or financial transparency.‍

How it worksRegister for the webinar using the form.You will receive a confirmation email.You will receive an email/text reminder with your access link one hour before the webinar begins.Click on the access link from the email and enjoy our free webinar.If you have any problems please contact us at support@femaleinvest.com

#### Meet the speakers

### How it works

Register for the webinar using the form.

You will receive a confirmation email.

You will receive an email/text reminder with your access link one hour before the webinar begins.

Click on the access link from the email and enjoy our free webinar.

If you have any problems please contact us at support@femaleinvest.com

## How to Talk Money with Your Partner

Money is emotional - and when you're in a relationship, it's shared. This webinar helps you start healthy conversations, avoid conflict, and build financial trust together.

You Will Learn:

Conversation starters for key money topics
How to handle financial differences and power dynamics
Tips for building joint plans without losing autonomy

This webinar is for… couples or individuals preparing for serious money talks, shared goals, or financial transparency.

‍

#### Meet the speakers

### You're registered!

Didn’t get the confirmation email? Check your spam/junk folder or contact us.

// CONSTANTS
  const EXISTING_COOKIES = document.cookie
  const FIKUM_BASEURL = 'https://fikum-appservice-prod.azurewebsites.net/api/call/'
  const CUID_URL = `${FIKUM_BASEURL}CustomerGenerateCUID`;
  const CURRENT_URL = window.location.href;
  // Reading the cookie for an existing Anonymous Id.
  const cookieAnonId = EXISTING_COOKIES.split(";").find((c) => c.includes("FI_anonymous_user_id"))
  const anonId = cookieAnonId ? cookieAnonId.split("=")[1] : self.crypto.randomUUID()

  // Id cookie expiration time
  const d = new Date();
  d.setTime(d.getTime() + (24 * 60 * 60 * 1000));
  let expires = "expires=" + d.toUTCString();
  if (!cookieAnonId) {
      document.cookie = "FI_anonymous_user_id" + "=" + anonId + ";" + expires;
  }

  // Method for tracking the click event
  const trackEvent = async (eventType, details) => {
    const eventIdResponse = await fetch(CUID_URL, {
        method: 'POST'
    });
    const eventIdData = await eventIdResponse.json();

    const type = eventType;
    if (type === null) return;

    const timezone = Intl.DateTimeFormat().resolvedOptions().timeZone;
    const event = {
        id: eventIdData.cuid,
        userId: anonId,
        type: type,
        createdAt: new Date(),
        sentAt: new Date(),
        details: details,
    }
    const trackUrl = `${FIKUM_BASEURL}AnonymousTrackEvent`;
    await fetch(trackUrl, {
      method: 'POST',
      headers: {
          'Content-Type': 'application/json'
      },
      body: JSON.stringify(event)
    });
  }

  const trackInviteAccepted = () => {
    const eventDetails = {
      inviteeEmail: email,
      inviterEmail: inviterEmail,
      inviteUrl: CURRENT_URL
    }
    trackEvent('FREE_WEBINAR_REFERRAL_INVITATION_ACCEPTED_ANONYMOUS', eventDetails);
  }

  let invitesLeft = 3;
  let maxInvites = 3;
  // Update invites left text
  const updateInvitesLeft = () => {
    const invitesLeftCount = document.getElementById('invites-left-counter');
    invitesLeft -= 1;
    invitesLeftCount.innerHTML = `${invitesLeft}`;
  }
  // Update invite button text
  const updateInviteButton = () => {
    const inviteButton = document.getElementById('invite-button');
    inviteButton.value = 'Invite sent ✔︎';
    setTimeout(() => {
      inviteButton.value = 'Invite';
    }, 2000)
  }
    // Validate input fields
  const validateForm = (form) => {
    return form.reportValidity();
  }
  const inviteFriend = () => {
      const inviteEmail = document.getElementById('invite-email').value;
      const inviteFirstName = document.getElementById('invite-first-name').value;
      const email = document.getElementById('Email-5').value;
	    const firstName = document.getElementById('First-Name-5').value;
      if(!inviteEmail || !inviteFirstName) return;
      updateInvitesLeft()
      updateInviteButton()
      // Track anonymous event for invite sent
      const link = `https://femaleinvest.com/webinar-invitation?fn=${inviteFirstName}&in=${firstName}&email=${encodeURIComponent(inviteEmail)}&ie=${encodeURIComponent(email)}`;
      const eventDetails = {
        inviterEmail: email,
        inviterFirstName: firstName,
        inviteeEmail: inviteEmail,
        inviteeFirstName: inviteFirstName,
        inviteUrl: link,
      }
      trackEvent("FREE_WEBINAR_REFERRAL_INVITATION_SENT_ANONYMOUS", eventDetails);
      document.getElementById('invite-email').value = '';
      document.getElementById('invite-first-name').value = '';
  }
  // Handle invite button click
  const handleOnInvite = (evt) => {
    evt.preventDefault();
    const valid = validateForm(evt.target.form);
    if(!valid) return;
    if(invitesLeft <= 0) {
      console.log("No invites left.")
    }
    else {
      console.log("Sending invites");
      inviteFriend();
    }
  };
  // Copy link to clipboard
  const handleOnCopyLink = (evt) => {
    evt.preventDefault();
    const valid = validateForm(evt.target.form);
    if(!valid) return;
    const inviteEmail = document.getElementById('invite-email').value;
    const inviteFirstName = document.getElementById('invite-first-name').value;
    const email = document.getElementById('Email-5').value;
    const firstName = document.getElementById('First-Name-5').value;
    console.log('inviteEmail: ', inviteEmail, ', inviteFirstName: ', inviteFirstName, ', email:', email, ', firstName: ', firstName);
  	if(!email || !firstName || !inviteEmail || !inviteFirstName) return;
		const link = `https://femaleinvest.com/webinar-invitation?fn=${inviteFirstName}&in=${firstName}&email=${inviteEmail}`;
    navigator.clipboard.writeText(link)
  	const inviteButton = document.getElementById('invite-button');
    const checkmarkIcon = document.getElementById('copy-link-checkmark-icon');
    const duplicateIcon = document.getElementById('copy-link-duplicate-icon');
    inviteButton.value = 'Link copied';
    duplicateIcon.style.display = 'none';
    checkmarkIcon.style.display = 'inline-block';
    setTimeout(() => {
      inviteButton.value = 'Invite';
      duplicateIcon.style.display = 'inline-block';
    	checkmarkIcon.style.display = 'none';
    }, 2000)
  }
    document.getElementById('invite-button').onclick = handleOnInvite;
    const copyLink = document.getElementById('copy-link');
    copyLink.onclick = handleOnCopyLink;

##### Explore other events

July 28, 2025

ONLINE/MEMBERS ONLY

The Ultimate Guide to Mortgages

August 6, 2025

ONLINE/MEMBERS ONLY

Budget Like a Boss

August 15, 2025

ONLINE/MEMBERS ONLY

Financial Self-Care

August 29, 2025

ONLINE/MEMBERS ONLY

Live Q&A

January 26, 2026

Lær at investere med Mia Wagner
FREE SIGN UP

March 12, 2026

Learn to Invest with Sara Davies
FREE SIGN UP

July 1, 2026

Fertility and Finances
FREE SIGN UP

August 31, 2026

How to Start Investing in 2026
FREE SIGN UP

August 31, 2026

Kom i gang med at investere i 2026
FREE SIGN UP

##### The Ultimate Guide to Mortgages

##### Budget Like a Boss

##### Financial Self-Care

##### Live Q&A

##### Lær at investere med Mia Wagner

##### Learn to Invest with Sara Davies

##### Fertility and Finances

##### How to Start Investing in 2026

##### Kom i gang med at investere i 2026

#### Stay
tuned
