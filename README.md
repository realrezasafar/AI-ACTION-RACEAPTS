# AI Action Receipts

A runnable Python example by Reza Safarzadeh. It illustrates a simple rule: **approval lets an agent try; a receipt lets it report success.**

A made-up agent drafts a message. A human reviews the exact recipient and content. The simulation reports what happened instead of defaulting to “Done.”

## Run it

Requires Python 3.10 or newer. No installs, credentials, or network access.

```sh
python3 demo.py
python3 -m unittest -v
```

| Scenario | Reported result |
| --- | --- |
| No approval, or the recipient or body changes | `WAITING_FOR_APPROVAL`; no attempt |
| The simulator returns a receipt | `SENT` in the simulation |
| The simulator rejects the action | `FAILED` |
| The attempt returns no receipt | `NO_RECEIPT`; outcome unknown, no automatic retry |

## Read the code

1. **Idea:** Look at `Draft`. The review covers both the recipient and message.
2. **Why:** Change either field after approval. The old approval should no longer count.
3. **How:** Read `execute`, then run `test_demo.py` to see how each outcome is checked.
4. **Try it:** Add a second simulated message and verify the receipt maps to the right attempt.

This is a local teaching demo, not ALIS production code or an email integration. It does not implement user authentication, durable approvals, or idempotent sends. A real provider's acceptance receipt also does not prove inbox delivery.
