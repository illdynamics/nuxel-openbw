# Security

Run as a regular Wayland user. Treat the web service as third-party code.
Keep system WebKitGTK and its sandbox dependencies updated. Never work around
a startup failure with sandbox overrides or certificate exceptions.

The launcher accepts no URLs. Cross-origin document loads are refused.
An explicit user gesture can prompt for a handoff to the system browser.
Page subresources and connections follow WebKit's normal origin policies.
The site can communicate with other hosts. Its privacy practices apply.
WebKit requests for camera, microphone, location and notifications are
denied. Pointer lock is permitted only for an active, focused site view.
A user-selected file in the page's file chooser may be shared with the site.

Private XDG directories separate browser state. They cannot protect against
malicious software already running as the same user. Diagnostics read
aggregate descriptors and counters without logging names, history or URLs.
Review output before sharing. Do not attach raw profiles, credentials,
hardware identifiers or private traces to issues.

Report sensitive issues privately to the maintainer using GitHub private
vulnerability reporting if available. Otherwise request a private contact
channel without posting exploit details or personal data.
