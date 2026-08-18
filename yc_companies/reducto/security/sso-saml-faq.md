# Single sign-on (SSO) FAQ - Reducto

**URL:** https://docs.reducto.ai/security/sso-saml-faq
**Description:** How to configure SAML or OIDC single sign-on for your Reducto organization.

---

### On this page

How SSO works at Reducto
Setup process
Frequently asked questions
SAML support
Attributes and provisioning
Login behavior
Need help?

## Single sign-on (SSO) FAQ

### ​
How SSO works at Reducto

Users sign in at accounts.reducto.ai. Enterprise SSO is configured per organization through a guided setup page. Once SSO is enabled for your organization, members can no longer log in with other methods such as email/password or magic link.

To get started, contact your Reducto account team or support. We will send you a shareable setup link that should guide you through the setup process.

### ​
Setup process

1

Request SSO for your organization

Contact your Reducto account team to enable Enterprise SSO for your organization. We can also generate a setup link for the person configuring your IdP, even if they do not have a Reducto account.
2

Follow the guided setup for your IdP

The setup page provides step-by-step guides for Entra ID (Azure AD), Okta, Google, OneLogin, JumpCloud, Duo, Rippling, and Ping Identity, plus a generic guide for any other SAML 2.0 or OIDC provider. It supplies the values to enter into your IdP, including the ACS URL and SP Entity ID.
3

Provide your IdP details

For SAML, you enter your IdP SSO URL, IdP Entity ID, and the token signing certificate. The guide then walks through mapping user attributes and, optionally, roles.
4

Finish and go live

After clicking Finish & Go Live, the setup page shows your organization’s login URL in the form https://auth.reducto.ai/saml/{org_slug}/login.

### ​
Frequently asked questions

#### ​
SAML support

Do you support SAML 2.0?

Which identity providers are supported?

What are the ACS URL and Entity ID?

Is the Sign on URL required? (Entra ID)

Can you provide a Service Provider metadata file?

Do you support automatic token signing certificate rollover?

#### ​
Attributes and provisioning

Which attributes should the SAML response include?

Do you support mapping roles from our IdP?

Do you support Just-In-Time (JIT) provisioning?

Do you support SCIM provisioning?

#### ​
Login behavior

Can members still log in with a password after SSO is enabled?

Do you support IdP-initiated login?

Who can configure SSO for our organization?

### ​
Need help?

Contact support@reducto.ai or your Reducto account team for SSO setup assistance.
