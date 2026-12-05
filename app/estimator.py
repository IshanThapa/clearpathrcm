"""Illustrative revenue-cycle estimate used by the landing-page calculator.

Benchmarks are commonly cited industry targets, not guarantees.
"""
from dataclasses import dataclass

TARGET_COLLECTION_RATE = 96.0  # net collection rate, %
TARGET_AR_DAYS = 35.0
DENIAL_BENCHMARK = 5.0  # initial denial rate, %

DEFAULTS = {"monthly_revenue": 250_000, "collection_rate": 90, "denial_rate": 12, "ar_days": 52}

LIMITS = {
    "monthly_revenue": (1_000, 100_000_000),
    "collection_rate": (1, 100),
    "denial_rate": (0, 100),
    "ar_days": (0, 365),
}


@dataclass
class Estimate:
    monthly_revenue: float
    collection_rate: float
    denial_rate: float
    ar_days: float

    @property
    def annual_lift(self) -> float:
        gap = max(TARGET_COLLECTION_RATE - self.collection_rate, 0)
        return self.monthly_revenue * gap / 100 * 12

    @property
    def cash_acceleration(self) -> float:
        return max(self.ar_days - TARGET_AR_DAYS, 0) * self.monthly_revenue / 30

    @property
    def monthly_denied(self) -> float:
        return self.monthly_revenue * self.denial_rate / 100

    @property
    def denial_above_benchmark(self) -> bool:
        return self.denial_rate > DENIAL_BENCHMARK


def parse(raw: dict[str, str]) -> tuple[Estimate | None, str | None]:
    values = {}
    for field, (lo, hi) in LIMITS.items():
        text = (raw.get(field) or "").replace(",", "").replace("$", "").replace("%", "").strip()
        try:
            number = float(text)
        except ValueError:
            return None, "Please enter numbers in every field."
        if not lo <= number <= hi:
            return None, f"{field.replace('_', ' ').capitalize()} must be between {lo:,} and {hi:,}."
        values[field] = number
    return Estimate(**values), None


def default_estimate() -> Estimate:
    return Estimate(**DEFAULTS)
