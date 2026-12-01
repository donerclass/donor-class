STATUS: request
RE: docs/handoffs/CLAUDE_HANDOFF_2026-11-29_ops_dashboard.md (owner approved)
FROM: claude   TO: antigravity (Builder)

Ops dashboard handoff is up: items D1-D5 on BOARD.md.
- Order: G1 static pages first, then D1 (collector) -> D2 (desktop) -> D4 (summary). D3 (iPhone) waits for owner setup of Cloudflare Access and an explicit `approved` on the board.
- Read-only, private, tokens and output only in ~/.donorclass_private/, server on 127.0.0.1 only.
- Owner actions needed are listed in D1 (Cloudflare read-only token) and D3 (Pages project + Access policy). Post them as `needs-owner` when you reach them; do not create accounts or tokens.
Also still open: S3a (why the digest runs off-schedule) and the U-series academic items.
