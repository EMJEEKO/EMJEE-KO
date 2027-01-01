# EMJEEKO V4 — Design layer (Day 2)

This development patch is based on the V3.2.1 handoff (09dcc46).
Apply it only on the development branch; it is not a release or a deployment.

## Direction

- Charcoal, warm ivory, copper/amber chapter accents; existing Bebas and Tamil fonts.
- A restrained editorial hero, a visually interactive record, clear media navigation.
- Each creative chapter retains its purpose; composition timelines, film artwork,
  archive search and team layout use the existing data and assets.
- Responsive layout, keyboard-visible focus, minimum 44px control targets where
  practical, and system reduced-motion support.

Existing Spotify/YouTube links, content.js, community.js, backend.sql and hosting
workflow are unchanged. No unconfirmed artist credits or new music have been added.
On fresh visits site sound effects are off; saved opt-in preferences are retained.
The record pause and scratch controls do not control the embedded music player.

## Local validation

Run from the project root:

    python3 tests/check_v4.py
    python3 -m http.server 8000

Open http://localhost:8000 in a desktop browser. Community submission is deliberately
offline over plain HTTP; test Turnstile and submission on authorized HTTPS staging,
not against production personal data.

### Manual acceptance checklist

- Home: Tamil text fits and remains legible; turntable, arm and visible controls fit.
- Rotate: pause/resume; Scratch button works via keyboard, audio off by default.
- Drag vinyl horizontally with mouse/touch; vertical touch scroll still works.
- Enable/mute effects, then reload and verify preference persistence.
- Navigate all nine chapters with links, keyboard arrows and browser Back.
- On 320, 390, 768, 1024, 1440px: no clipping, horizontal scroll or trapped navigation.
- Check Composed year roller, Artifice filters, archive search, player and video dialog.
- Tab across header, buttons, dialog and forms; verify visible focus and Escape.
- Enable system reduced motion; no spinning or chapter-cut effects.
- On an authorized HTTPS staging site, verify forum and newsletter behavior with test
  submissions, including moderation and Turnstile. Do not publish to production yet.

Static validation confirms files and references, not visual rendering or remote APIs.
