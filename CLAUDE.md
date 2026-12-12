# Rules for this project

These rules apply to anyone working on this repo, people or AI. This repo is the **private cloud storage and sync hub** for Metrix Enterprises. It holds progress, decisions, business facts, the backlog and the brand kit. It is not a website or web app, so there is nothing to build or deploy.

**At the start of every session, read `progress.md`, `backlog.md` and `decisions.md` first. At the end, update them.**

## Working with the owner
- Use plain, simple English and keep answers short. The owner reads replies on a phone.
- For anything big, share the plan and ask first. Small fixes can just be done.
- Never guess business facts; ask (see "Business facts" below).
- Before publishing, sending or paying for anything outside this repo, show the owner and wait for "go".

## Git workflow
- This repo is storage, not an app. Work only on `main`: commit and push straight to `main`. No other branches, no pull requests, no merges (D-002, confirmed by the owner 2026-12-12). Commit small and often, with a clear message.
- Never commit passwords, OTPs, bank or card numbers, API keys or account logins (D-003).

## Keep the docs up to date
| When you… | Update |
|---|---|
| Finish any piece of work | `progress.md`: add a line under today's date and refresh "Where we are" |
| Start or finish a backlog item | `backlog.md`: tick it when done; add new work you discover |
| Make a choice between options | `decisions.md`: add a new numbered entry. Never change an old one; replace it with a new one |
| Learn a business fact | `business.md` |
| Learn what a channel or asset needs | `requirements.md` |
| Change the brand kit | `brand/` files, then `progress.md` and `decisions.md` |
| Change how this repo is laid out | `README.md` |

## Business facts
- Never invent business facts (contacts, addresses, domain, prices, figures). If a fact is not in `business.md`, ask the owner and list it in `backlog.md` under "Waiting on the owner".
- Brand name is **Metrix Enterprises**. In the logo: **METRIX** with the E drawn as three Bright Blue bars, and **ENTERPRISES**. Lower case for files and handles: `metrix-enterprises`.

## Brand rules (short; full rules in `brand/metrix-brand-guidelines.pdf`)
- Never redraw or retype the logo. Use the master files in `brand/01-logos/`.
- Stroke rule: symbol stroke **X**, METRIX stroke **X/2**, ENTERPRISES stroke **X/4** (D-004).
- Colours: Navy `#0A2D6B`, Bright Blue `#007BFF`, Steel Grey `#6B7280`, White. Font: Montserrat.
- To regenerate logos, use `brand/source/scripts/` (Python; geometry in `core.py`).
