# Break-Even Calculator

Built by [VisionQuantech](https://visionquantech.com) — AI agents, apps & tools for small businesses.

Fixed cost / (unit price - unit variable cost): how many units you must sell to cover all costs, plus the break-even revenue and the units needed for a target profit.

## Run

```bash
python3 app.py            # http://localhost:8000
PORT=9001 python3 app.py  # custom port
```

Stdlib only. No keys, no sign-in, nothing uploaded. Local JSON storage under `data/`.

## Tests

```bash
python3 test_sim.py    # engine tests, no server
python3 test_live.py   # live-server HTTP tests
```

## Rules

- Contribution margin per unit = unit price - unit variable cost.
- Break-even units = fixed cost / contribution margin per unit; break-even revenue = fixed cost / (contribution margin / unit price).
- Units are rounded UP (ceil): you cannot sell part of a unit.
- A zero or negative contribution margin is an error, never a number — at that price the business never breaks even.

Sources (11 Nov 2026 search): Xero break-even formula glossary; U.S. Small Business Administration definition via jim.com; ponderloop.com break-even calculator (rounding-up rule).