---
name: cleanroom-app-lens
description: Lawful, evidence-first analysis of an app feature you own or are authorized to examine, with permission/privacy audit, clean-room spec, rebuild plan and acceptance tests. Never for cloning third-party apps, bypassing DRM/licences, or copying code/assets/secrets.
---

# Cleanroom App Lens

An original, clean-room skill. It does not decompile for you and ships no
reverse-engineering engine; it makes the *investigation* trustworthy:
authorization first, evidence labelled, privacy audited, spec written in your
own words, rebuild tested against the spec.

## Hard gate — check before anything else
Proceed only when at least one is true and recorded:
- You own the software, or
- You have written authorization from the owner, or
- It is a CTF / education target designed to be examined, or
- It is open-source and you respect its licence.

Stop and refuse: bypassing DRM, licence checks, paywalls, anti-cheat,
authentication or bot protection; extracting credentials, keys or tokens;
copying proprietary code, assets, text or branding; cloning a third-party
app. Possessing a file is **not** authorization.

## Workflow
1. **One question.** Name the exact behaviour to understand
   ("how does offline sync resolve conflicts?"), never "copy this app".
2. **Inventory.** Target name, version, SHA-256, source, authorization basis
   and scope. Record before touching anything.
3. **Static first.** Metadata, manifests, public docs/APIs, your own source.
   Do not execute untrusted targets. Runtime or network observation only with
   explicit authorization, on your own device/account, in isolation.
4. **Permission & privacy audit.** List every permission, sensor, network
   endpoint category and data type; mark each: needed / excessive / unknown,
   with the evidence. Flag anything leaving the device.
5. **Evidence ledger.** Every claim labelled `OBSERVED` (you saw it, cite
   where), `INFERRED` (reasoned, say from what), or `UNKNOWN`. Decompiled or
   inferred output can be wrong — never present it as fact.
6. **Clean-room spec.** Behaviour and interface only, in original words:
   inputs, outputs, states, errors, edge cases. No copied code, assets,
   strings, or branding. If you cannot describe it without copying, stop.
7. **Rebuild plan.** Original implementation from the spec, smallest version
   first, with acceptance tests written *before* code.
8. **Verify.** Run the acceptance tests against the spec, run
   `validate.py` on the report, and report gaps honestly.

## Safety rules
- Analysis output can contain secrets, paths and memory contents: treat it as
  private; never publish or send it out. Redact before sharing a report.
- Local analysis is not a sandbox: hostile targets need isolation and
  resource limits.
- Commercial tools (Hopper, IDA, JEB) need their own paid licence. This
  skill needs none of them.
- When in doubt about authorization, ask the owner — or stop.

## Report format
Use the templates in `templates/` and validate the JSON summary:

```bash
python3 validate.py examples/dummy-report.json
```

Exit code 0 = complete, authorized, no secret patterns, no banned goal.
