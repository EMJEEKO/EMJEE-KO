# EMJEEKO V4.0.0 — Technical Architecture

## Project

EMJEEKO / EMJEEகோ official artist website.

## Current baseline

Version: V3.2.1
Development target: V4.0.0
Baseline commit: 09dcc468bf1bb1bedb11a1490ccab191a2cabbed

## Frontend

- HTML5
- CSS3
- Vanilla JavaScript
- Custom Tamil and English fonts
- Responsive chapter-based navigation
- Interactive turntable and sound effects
- Embedded music and video services

## Backend

Existing frontend communicates with a Cloudflare Worker.

Previously documented integrations:
- Cloudflare Workers
- Cloudflare D1
- Cloudflare Turnstile
- Resend

The original Worker source is not present in the handoff.

Production backend ownership, deployed implementation,
database state and secret configuration remain unverified.

## Hosting

Existing: GitHub Pages

Proposed: Cloudflare Pages with Cloudflare Workers.

Final deployment selection remains pending.

## Git workflow

origin:
VIKNESHRAJD/EMJEE-KO

emjeeko:
EMJEEKO/EMJEE-KO

main:
Stable release branch

development:
V4 development branch

v3.2.1:
Verified source baseline

## Security

Never commit credentials, API keys, environment secrets,
database exports containing personal information, or
Cloudflare authentication tokens.

## Migration policy

- Preserve the original GitHub repository.
- Preserve the existing V3.2.1 tag.
- Develop V4 on development.
- Verify functionality before merging into main.
- Do not deploy to production without approval.
