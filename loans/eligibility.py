from decimal import Decimal


def assess_ordinary_loan_eligibility(
    requested_amount,
    savings_months,
    savings_balance,
    share_count,
    has_acceptable_security=False
):
    """
    Assess ordinary loan eligibility using SACCO SRS requirements.

    Passing means eligible for loan committee consideration,
    not automatic loan approval.
    """

    issues = []

    requested_amount = Decimal(str(requested_amount))
    savings_balance = Decimal(str(savings_balance))

    if savings_months < 6:
        issues.append("Member must have at least 6 months of savings history.")

    if savings_balance < requested_amount * Decimal("0.25"):
        issues.append("Savings must be at least 25% of the requested loan amount.")

    if share_count < 10:
        issues.append("Member must own at least 10 shares.")

    if requested_amount > Decimal("500000") and not has_acceptable_security:
        issues.append("Acceptable household or other asset security is required.")

    return {
        "eligible": len(issues) == 0,
        "issues": issues,
        "message": (
            "Eligible for loan committee consideration."
            if not issues
            else "Not eligible for loan committee consideration."
        )
    }