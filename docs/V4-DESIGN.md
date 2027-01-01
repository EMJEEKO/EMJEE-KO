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
## Glide revision

- Floating glass navigation capsule with all nine chapter names. On small screens,
  swipe horizontally through the menu; no hamburger or overflow menu.
- Continuous vinyl spin with visual scratch offsets, no pause button.
- Existing musical and scratch interaction effects are always enabled when the
  browser grants audio playback after a trusted gesture. No website sound toggle.
  Browser/tab-level mute remains available. Embedded music is still started
  through the original artist player; no automatic full-track playback is added.
- Native wheel and touch scrolling. No additional inertia or snapping.
- Each chapter scrolls until its bottom reaches the viewport edge, then stays
  behind the next one. The outgoing panel darkens and tilts slightly.
  Anchor links target stationary tracks. Reduced motion and keyboard focus
  disable the overlap. Check long chapters, reverse scrolling and form focus.
- Run node tests/scroll.cjs for panel geometry checks.

## Local validation

Run from the project root:

    python3 tests/check_v4.py
    python3 -m http.server 8000

Open http://localhost:8000 in a desktop browser. Community submission is deliberately
offline over plain HTTP; test Turnstile and submission on authorized HTTPS staging,
not against production personal data.

### Manual acceptance checklist

- Home: Tamil text fits and remains legible; turntable, arm and visible controls fit.
- Verify vinyl continuously rotates; no pause button; Scratch works via keyboard.
- Drag vinyl horizontally with mouse/touch; vertical touch scroll still works.
- Click or tap; verify existing sound effects unlock automatically. No sound toggle.
- Navigate all nine chapters with direct floating menu links, keyboard arrows and browser Back; swipe the mobile menu.
- Scroll freely with wheel/trackpad/touch, including fast movement and interrupted navigation.
- On 320, 390, 768, 1024, 1440px: no clipping, horizontal scroll or trapped navigation.
- Check Composed year roller, Artifice filters, archive search, player and video dialog.
- Tab across header, buttons, dialog and forms; verify visible focus and Escape.
- Enable system reduced motion; no spinning or reveal animation.
- On an authorized HTTPS staging site, verify forum and newsletter behavior with test
  submissions, including moderation and Turnstile. Do not publish to production yet.

Static validation confirms files and references, not visual rendering or remote APIs.
