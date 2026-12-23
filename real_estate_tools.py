"""Small real-estate calculators for Boston-area home buyers.

Written by Muse for Jie Lin (Space Realty).
No dependencies. Run: python3 real_estate_tools.py
"""


def monthly_payment(price, down_pct=20, rate_pct=6.5, years=30,
                    tax_rate_pct=1.1, insurance_monthly=150):
    """Estimate monthly PITI payment."""
    loan = price * (1 - down_pct / 100)
    r = rate_pct / 100 / 12
    n = years * 12
    pi = loan * r / (1 - (1 + r) ** -n) if r else loan / n
    tax = price * tax_rate_pct / 100 / 12
    return {
        "loan": round(loan),
        "principal_interest": round(pi),
        "tax": round(tax),
        "insurance": insurance_monthly,
        "total_monthly": round(pi + tax + insurance_monthly),
    }


def price_per_sqft(price, sqft):
    return round(price / sqft, 2)


def cma_range(comps):
    """comps: list of (sold_price, sqft). Returns low/mid/high $/sqft."""
    rates = sorted(price_per_sqft(p, s) for p, s in comps)
    mid = rates[len(rates) // 2] if len(rates) % 2 else \
        (rates[len(rates) // 2 - 1] + rates[len(rates) // 2]) / 2
    return {"low": rates[0], "median": round(mid, 2), "high": rates[-1]}


if __name__ == "__main__":
    print("Example: $650,000 home, 20% down, 6.5% / 30yr")
    for k, v in monthly_payment(650_000).items():
        print(f"  {k}: ${v:,}")
    print("CMA $/sqft range:", cma_range([(620_000, 1400), (655_000, 1500), (690_000, 1550)]))
