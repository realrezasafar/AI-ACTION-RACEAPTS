# When an AI agent times out, should it try again?

Suppose an assistant tries to send a message after you approve it. The request times out. The provider might have accepted it, or it might never have arrived. A second send could deliver the same message twice.

## A three-case check before release

| Simulate this | Expect this |
| --- | --- |
| Change the recipient or message after approval. | Ask for fresh approval before attempting the changed action. |
| Return an acceptance receipt for the exact attempt. | Report provider acceptance. Claim delivery only if you also have delivery evidence. |
| Return a timeout or no receipt. | Report “I couldn’t confirm it was sent” and check the original attempt before retrying. |

If the provider has no way to check the original attempt, keep the outcome unknown. Design retries around the provider’s documented idempotency guarantees, where available. Don’t assume an idempotency key works without testing it.

[Run the local Python simulation](../README.md#run-it) to see the three outcomes without sending anything. For a longer treatment of retries, evaluation, and operations for solo builders, see [The Durable Operating Manual](https://helloalis.com/manual) from ALIS.
