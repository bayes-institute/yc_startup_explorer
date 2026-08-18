# The case for a transactional email template builder | Waypoint

**URL:** https://www.usewaypoint.com/blog/the-case-for-a-transactional-email-template-builder
**Description:** By Jordan Isip (co-founder)

---

## The case for a transactional email template builder

### Why do software teams still hand-code email templates?

This became one of the key questions during our initial research for Waypoint. Of course, coding templates will never go away – just like coding websites has a time and place. However, as no-code platforms have become much more prevalent for building websites, applications, and internal tools, we were curious why email hasn't followed a similar path.

You might be thinking, but what about those email template builders on services like Mailchimp and SendGrid that have been around for over a decade?

It turns out, these template builders were simply not designed for the kinds of emails that software teams typically send. They were designed for the marketing team to create email newsletters that contain little to no dynamic content (outside of a simple variable or two). So while these existing builders work for email campaign blasts, they would quickly fall flat when working with product-triggered 'transactional emails' like receipts, confirmations, alerts, reports.

This results in teams continuing to fall back on engineers hand-coding email templates (either using straight HTML or with a component library like MJML) within their codebase.

While the code approach is certainly a flexible solution, the big problem with this approach is that it results in engineers having to maintain these emails. As the team and product grows, this leads to endless engineering bottlenecks and a backlog of changes that never get prioritized.

### It's time for a transactional email template builder

What if there was a better way that could streamline this collaboration process?

Enter a template builder designed for transactional email templates.

At Waypoint, we built exactly this and bundled it with our email API service. This approach enables teams to create data-rich templates and then once the template is setup, developers can send data through the API to send the email.

Waypoint's sample template gallery.

#### The template building experience

Since transactional email templates are much more complicated than marketing emails, we've built a suite of features within our builder that makes for a great experience between the designer and developer – all without code.

Template can can be immediately previewed with test data.

Advanced blocks like loops, progress bars, and avatars can be created without custom HTML.

Text can be formatted in Markdown and can reference LiquidJS variables and LiquidJS filters.

Blocks can be conditionally hidden based on variables.

Test data scenarios can be created to simplify testing different template states.

Option to prevent sending if referenced template data is missing.

Navigator panel with drag and drop.

See some of these features in action:

Video showing the template building experience on Waypoint.

As it turns out, this approach has been a breath of fresh air for collaborative product teams:

#### Compared to existing builders

When comparing Waypoint's building experience to existing dynamic template builders similar to SendGrid, the differences are easy to spot when working with data-rich templates.

Screenshot of Waypoint's template builder (top) vs SendGrid's template builder (bottom).

These differences are even more pronounced when doing more advanced templating. In the example below, Waypoint has a way to visually build loops and conditionals while SendGrid requires HTML with Handlebar templating code.

Screenshot of Waypoint’s template builder visually editing a template with a 'loop' block (top) vs having to use custom HTML and Handlebar templating on SendGrid (bottom).

### Conclusion

If you're on a product team and your application sends transactional emails, it's worth considering a new approach to emails that reduce bottlenecks. You may already be using powerful no-code builders for the inherit collaboration benefits – why not do the same the same for your product emails?

Waypoint home

Waypoint template gallery

Waypoint template basics
