from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date

CATEGORY_RULES = {
    "Food": {"restaurant", "cafe", "coffee", "starbucks", "swiggy", "zomato", "grocery", "food"},
    "Travel": {"uber", "ola", "taxi", "flight", "train", "metro", "fuel", "petrol", "hotel"},
    "Shopping": {"amazon", "flipkart", "mall", "clothing", "shoes", "shopping"},
    "Utilities": {"electricity", "water", "internet", "broadband", "mobile", "rent", "gas", "bill"},
    "Entertainment": {"netflix", "spotify", "cinema", "movie", "game", "concert"},
    "Health": {"doctor", "hospital", "pharmacy", "medicine", "clinic", "gym"},
    "Education": {"course", "book", "tuition", "school", "college", "udemy"},
}


@dataclass(frozen=True)
class ParsedExpense:
    description: str
    amount: float


def categorize(description: str) -> str:
    words = set(re.findall(r"[a-z]+", description.lower()))
    scores = {category: len(words & terms) for category, terms in CATEGORY_RULES.items()}
    best = max(scores, key=scores.get)
    return best if scores[best] else "Other"


def parse_expense(value: str) -> ParsedExpense:
    match = re.fullmatch(r"\s*(.+?)\s+([0-9]+(?:\.[0-9]{1,2})?)\s*", value)
    if not match:
        raise ValueError("Use the format 'Description 320'.")
    amount = float(match.group(2))
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    return ParsedExpense(match.group(1).strip(), amount)


def valid_date(value: str) -> str:
    return date.fromisoformat(value).isoformat()

