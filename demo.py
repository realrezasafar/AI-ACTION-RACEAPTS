"""Offline teaching example: human approval is not a send receipt."""
from dataclasses import dataclass
from enum import Enum


class Status(str, Enum):
    WAITING = "WAITING_FOR_APPROVAL"
    SENT = "SENT"
    FAILED = "FAILED"
    UNKNOWN = "NO_RECEIPT"


@dataclass(frozen=True)
class Draft:
    recipient: str
    body: str


@dataclass(frozen=True)
class Result:
    status: Status
    receipt: str | None = None


class FakeSender:
    """In-memory simulator. Never touches a mailbox or the network."""

    def __init__(self, outcome: str = "success") -> None:
        self.outcome = outcome
        self.attempts: list[Draft] = []

    def send(self, draft: Draft) -> str | None:
        self.attempts.append(draft)
        if self.outcome == "reject":
            raise ValueError("Simulator rejected the message")
        if self.outcome == "no-receipt":
            return None
        return f"simulated-receipt-{len(self.attempts):03d}"


def execute(draft: Draft, approved_draft: Draft | None, sender: FakeSender) -> Result:
    # Treat the approval as a snapshot of the exact recipient AND content.
    if approved_draft != draft:
        return Result(Status.WAITING)
    try:
        receipt = sender.send(draft)
    except ValueError:  # Only the fake sender's definite rejection.
        return Result(Status.FAILED)
    if not receipt:
        # No receipt does not prove failure, and it does not justify a retry.
        return Result(Status.UNKNOWN)
    return Result(Status.SENT, receipt)


if __name__ == "__main__":
    draft = Draft("customer@example.invalid", "Your sample order is ready.")
    for label, approval, outcome in [
        ("Not approved", None, "success"),
        ("Approved + receipt", draft, "success"),
        ("Approved + rejected", draft, "reject"),
        ("Approved + no receipt", draft, "no-receipt"),
    ]:
        sender = FakeSender(outcome)
        result = execute(draft, approval, sender)
        print(f"{label}: {result.status.value}; "
              f"attempts={len(sender.attempts)}; receipt={result.receipt or 'none'}")
