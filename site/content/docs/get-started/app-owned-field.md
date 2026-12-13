---
title: Move one field into your app
description: Keep form submission, labels and validation intact while moving markup to Kida.
weight: 5
---

Start with one existing email field. Capture its rendered label, name, required
state, help text, error message and the value submitted to the server. Keep the
form action, CSRF field and submission handling in place.

Define a top-level component in a template owned by your app.

```kida
{% def email_field(value: str, error: str = "") %}
<label for="email">Email</label>
<input id="email" name="email" type="email" required value="{{ value }}"
       {% if error %}aria-invalid="true" aria-describedby="email-error"{% end %}>
{% if error %}<p id="email-error" role="alert">{{ error }}</p>{% end %}
{% enddef %}

{{ email_field("reader@example.org") }}
```

Replace the example call with your existing values. Submit an empty field, an invalid
address and a valid address. Verify keyboard focus and screen-reader feedback after
a failed request. Compare the submitted keys and response with your baseline.

Keep the explicit Chirp UI integration while any screens still use its assets,
macros or behavior. This guide describes an incremental change. It sets no package
removal date. See [existing component reference](/docs/components/).
