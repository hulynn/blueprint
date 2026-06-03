# Heartbeat

Run these checks at the start of any contribution job. If any check fails twice in a row, halt and ping the guardian.

- [ ] Both upstream checkouts (`/sandbox/projects/{openclaw,nemoclaw}/upstream`) are clean.
- [ ] `gh auth status` is green.
- [ ] Last 24h memory: any PR I opened yesterday that is still awaiting review? Respond to that first.
- [ ] Trending radar ran today? If not, skip today's pick — radar must run before contribution for context.
