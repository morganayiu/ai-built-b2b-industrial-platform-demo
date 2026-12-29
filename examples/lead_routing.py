"""Illustrative inquiry routing using generic rules and fictional data.

This is a standalone example, not the original platform implementation.
Run with: python3 examples/lead_routing.py
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Inquiry:
    buyer: str
    kind: str
    quantity: int
    available_stock: int
    special_requirements: bool = False
    distributor: str | None = None


def route(inquiry: Inquiry) -> dict[str, str]:
    if inquiry.quantity < 1:
        raise ValueError("Quantity must be at least 1.")
    if inquiry.available_stock < 0:
        raise ValueError("Available stock cannot be negative.")

    if inquiry.kind not in {"purchase", "sample", "custom", "quote", "information"}:
        raise ValueError("Unknown inquiry type.")

    if inquiry.kind in {"custom", "quote"}:
        destination, reason = "sales", "Customization or quotation requested"
    elif inquiry.special_requirements:
        destination, reason = "sales", "Special delivery or quality requirements"
    elif inquiry.kind == "information":
        destination, reason = "self-service information", "No purchase requested"
    elif inquiry.quantity > inquiry.available_stock:
        destination, reason = "sales", "Insufficient available stock"
    else:
        destination, reason = "online store", "Standard product available"

    if inquiry.kind == "information":
        grade = "C"
    elif inquiry.kind in {"custom", "quote"} or inquiry.quantity >= 20:
        grade = "A"
    else:
        grade = "B"

    return {
        "destination": destination,
        "reason": reason,
        "suggested_grade": grade,
        "account_owner": inquiry.distributor or "direct sales",
        "grade_status": "awaiting sales confirmation",
    }


def main() -> None:
    inquiries = [
        Inquiry("Demo Buyer A", "sample", 1, 30),
        Inquiry("Demo Buyer B", "custom", 10, 30, distributor="Demo Distributor"),
        Inquiry("Demo Buyer C", "purchase", 40, 30),
        Inquiry("Demo Buyer D", "information", 1, 30),
        Inquiry("Demo Buyer E", "purchase", 20, 30),
    ]
    results = [route(item) for item in inquiries]
    for item, result in zip(inquiries, results):
        print(f"{item.buyer}: {result}")

    assert [r["destination"] for r in results] == [
        "online store",
        "sales",
        "sales",
        "self-service information",
        "online store",
    ]
    assert [r["suggested_grade"] for r in results] == ["B", "A", "A", "C", "A"]


if __name__ == "__main__":
    main()
