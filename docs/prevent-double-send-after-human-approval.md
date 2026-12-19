# One approval, one send: handle the timeout without guessing

An operator approves an exact email. The send call times out. A retry worker wakes up. Is the email safe to send again? **Not until you know what happened to the first attempt.** A timeout is not evidence that the provider did nothing.

## Keep approval separate from delivery

Before requesting approval, save an immutable revision of the action: operation, sender account, recipients, message body and attachment versions. Show those details to the reviewer. Approval refers to that revision, not the mutable draft. If the destination or content changes, require a new approval before sending it.

When the reviewer approves, use one database transaction to record that approval and create an outbox entry keyed by the approved action revision. A unique constraint on that key prevents two clicks from creating two jobs. Have a worker atomically claim the job before it calls the provider. This protects scheduling and claiming locally; **it does not make the remote send exactly-once**.

## What the worker should do

| Observation | Safe response |
| --- | --- |
| The provider accepts the send and returns a message ID. | Store the receipt. Report “accepted by provider,” not “delivered.” |
| The provider explicitly rejects the request before any side effect. | Record the rejection. Retry only if the error is retryable and the pending revision is still approved. |
| The call times out after dispatch, or the worker crashes before recording the receipt. | Mark the outcome unknown. Reconcile with the provider; if its documented idempotency support applies, reuse the same key within its guarantee window. Otherwise do not automatically resend while the outcome is unknown. |
| A worker's lease expires after dispatch began. | Recover the job as unknown, not as a fresh send. Lease expiry is not evidence that the provider did nothing. |

Before dispatch, recheck that the job is still authorized for this exact revision. Once downstream execution starts, cancelling a local job does not reliably cancel the provider action.

## Try this without sending real mail

Use a fake send service and force it to accept a message but never return a response. Run the recovery worker twice. It should leave the outcome unknown until it can reconcile it, then record the original receipt without producing a second send. Repeat with two approval clicks and a recipient change: the same approval schedules one job, and it never authorizes the changed recipient.

This is a synthetic example, not a claim about a live email or a production feature. See [the approval demo](https://youtube.com/shorts/2uqZxwcoe1M), [a test for the human-review handoff](test-a-human-review-handoff.md), and [what to check after an agent timeout](when-an-ai-agent-times-out.md).
