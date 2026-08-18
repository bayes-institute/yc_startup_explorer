# How to send branded emails on Webflow (using Webflow Logic) | Waypoint

**URL:** https://www.usewaypoint.com/blog/how-to-send-branded-emails-on-webflow
**Description:** By Jordan Isip (co-founder)

---

## How to send branded emails on Webflow (using Webflow Logic)

### 1. Build the dynamic email template on Waypoint

Let's get started by building the email template we want to send. In this example, let's pretend we want to send a confirmation email to a user after they submit a form on our Webflow website.

For simplicity, we'll just send a copy of the message after a form submission. However, this same method could be used for more advanced use cases such as notifying a user after they have posted their first listing on a marketplace (learn more about marketplace emails).

To build our template, we'll use Waypoint's block-based builder which allows us to create a template like the one below in minutes.

For a step-by-step guide on getting started on Waypoint, check out the quick start guide.

Now that we have a static version of the template, let's mock some data that we'll expect to be received from a Webflow form. From the 'Data' tab, set add a JSON payload for the name, email, and message.

### 2. Create a form on Webflow

Now let's create a form on Webflow to capture the data inputs. In this case, we'll just have a couple text fields for the name and email address, a textarea for the message, and a submit button.

We'll also want to add a name in the form block settings that we'll reference in the next step (eg. 'Email form').

For more information on building forms, head to the Webflow University.

### 3. Setup Webflow Logic to send emails

With a form in place, we'll now want to setup an automated workflow so that the when someone submits our form, it will pass data to Waypoint to send the templated email that we setup in step 1.

For this automation, we'll use Webflow's Logic tool.

#### Create Logic Flow

First, switch to the Logic tab on the Webflow builder.

Click on "+ New flow" and give it a name. Eg. "Email on Waypoint".

#### Create Flow trigger

Select a trigger and click 'Form submission'.

In the trigger settings dropdown, select the form that we had created in step 2 (eg. 'Email form').

#### Create Flow action

Now that we have a trigger setup on our form, we'll want to create an action in the Flow to send the email.

While there is a built-in action to 'Send email notification' through Webflow, this option won't work for us since it can only be sent to internal project collaborators (also it can only send plain text emails).

So in our case, we'll connect Webflow to our Waypoint template by using an 'HTTP request' action (learn more about HTTP requests on Webflow Logic).

Now let's fill out the HTTP request form to point to the Waypoint API.

Give the action a 'block name' (eg. 'Email on Waypoint')

For Authentication, we'll select "Username & password"

For Credential, we'll add our Waypoint API key (learn more).

For request method: use "POST"

For the URL, we'll use the API endpoint url for sending templated messages "https://live.waypointapi.com/v1/email_messages"

Add the header: "Content Type" : "application/json"

For the body, we'll use the JSON payload below and map Webflow data to the variables (hint: click the dot/plus on the top left of the field to add a dynamic variable).

### 4. Deploy form and test

At this point, we can publish the form on our Webflow site to give it a go with live data.

Now when users fill out this form, they will receive the confirmation email that we had setup.

Additionally, we can monitor all of the sent emails and it's deliverability metrics from Waypoint's dashboard (learn more).

### Wrap up

Since emails can be seen as the 'glue of UX', Waypoint with Webflow (website builder, CMS, and Logic tool) can be a powerful combination for an end-to-end experience for users.

If you want to build your own email templates, get started on Waypoint today with a free trial workspace.

Waypoint overview

Waypoint quick start guide

Webflow University

Email template gallery
