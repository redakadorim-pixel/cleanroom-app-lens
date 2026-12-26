# Cleanroom App Lens

A clean-room agent skill for understanding **how a feature works** in software
you own or are authorized to examine — then rebuilding that behaviour
originally, with evidence, a privacy audit, and tests.

It is deliberately *not* a decompiler and ships no reverse-engineering
engine, no MCP server, and no heavy toolchain. The hard part of lawful
feature analysis is not extraction; it is proving you were allowed to look,
separating fact from inference, and writing a spec clean enough to rebuild
from. That is what this skill enforces.

## What it does

1. **Authorization gate** — own / written permission / CTF / open-source,
   recorded before anything is touched. No basis, no analysis.
2. **One precise question** about one behaviour, not "clone this app".
3. **Permission & privacy audit** — every permission, sensor and data flow
   marked needed / excessive / unknown, with evidence.
4. **Evidence ledger** — every claim labelled `OBSERVED`, `INFERRED`, or
   `UNKNOWN`, each with its source.
5. **Clean-room spec** — inputs, outputs, states, errors, edge cases, in
   original words. No copied code, assets, text or branding.
6. **Rebuild plan + acceptance tests** written before code, verified after.
7. **Validator** — `validate.py` (Python stdlib only) checks a JSON report
   for completeness, an allowed authorization basis, secret patterns, and
   banned goals (DRM/licence bypass, credential extraction, cloning).

## Use

Give [`SKILL.md`](SKILL.md) to a skills-compatible AI agent, then ask it to
analyse a feature of **your own** app. Templates live in
[`templates/`](templates/); a passing dummy report is in
[`examples/dummy-report.json`](examples/dummy-report.json):

```bash
python3 validate.py examples/dummy-report.json
# OK: authorized, complete, no secrets, no banned goal
```

## Hard limits (by design)

- No bypassing DRM, licence checks, paywalls, anti-cheat, authentication or
  bot protection.
- No extracting credentials, keys, tokens or other people's data.
- No copying proprietary code, assets, strings or branding.
- Possessing a file is not authorization.

## License

MIT — see [LICENSE](LICENSE).
