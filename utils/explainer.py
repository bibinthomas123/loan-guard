"""
explainer.py
------------
Plain-English explanations and recommendations for each predatory clause type.
This is the "translation layer" that makes legal jargon understandable.
"""

CLAUSE_EXPLANATIONS: dict[str, dict] = {
    "Balloon Payment": {
        "explanation": (
            "You'll make small monthly payments, but at the end of the loan you owe one "
            "giant lump sum (the 'balloon'). If you can't pay it, you may lose your asset "
            "or be forced into a costly refinance — often with the same lender."
        ),
        "recommendation": (
            "Ask the lender to show you the exact balloon amount and when it's due. "
            "Make sure you have a clear plan to pay it — savings, sale of the asset, or "
            "a confirmed refinance option. If you can't answer that question, don't sign."
        ),
    },
    "Prepayment Penalty": {
        "explanation": (
            "If you pay off the loan early — even with your own money — the lender charges "
            "you a fee. This traps you in the loan and stops you from refinancing to a "
            "better rate later."
        ),
        "recommendation": (
            "Negotiate to remove this clause before signing. If the lender won't budge, "
            "calculate the penalty against your expected savings from early repayment."
        ),
    },
    "Confession of Judgment": {
        "explanation": (
            "You're signing away your right to defend yourself in court. If the lender "
            "claims you defaulted, they can get a court judgment against you — freezing "
            "your bank account or seizing assets — without you being notified first."
        ),
        "recommendation": (
            "Do NOT sign any document with this clause. It is banned in many US states "
            "and is considered one of the most predatory terms in any loan contract."
        ),
    },
    "Wage Assignment": {
        "explanation": (
            "You're authorizing the lender to take money directly from your paycheck "
            "before you even receive it — without needing a court order. You lose control "
            "of your own salary."
        ),
        "recommendation": (
            "Refuse to sign any loan with this clause. It is illegal in many states. "
            "Contact your state attorney general's office if a lender insists on it."
        ),
    },
    "Mandatory Arbitration": {
        "explanation": (
            "You give up your right to sue the lender in court or join a class-action "
            "lawsuit. Disputes go to a private arbitrator — often one the lender selects — "
            "whose decision is nearly impossible to appeal."
        ),
        "recommendation": (
            "Try to strike this clause. If the lender refuses, understand that you're "
            "giving up significant legal protections. The Consumer Financial Protection "
            "Bureau (CFPB) has resources on your rights."
        ),
    },
    "Excessive Interest Rate (APR > 36%)": {
        "explanation": (
            "An APR above 36% is widely considered the threshold for predatory lending "
            "by consumer advocates and regulators. At high rates, interest can exceed "
            "the principal — meaning you pay back far more than you borrowed."
        ),
        "recommendation": (
            "Compare with credit unions, community banks, or CDFI lenders who often "
            "offer rates under 28%. Use an APR calculator to see your total repayment cost."
        ),
    },
    "Automatic Loan Renewal": {
        "explanation": (
            "If you can't pay the full balance on the due date, the loan automatically "
            "rolls over — and you're charged another round of fees and interest. This "
            "is the primary trap in payday and title loans, causing debt to spiral."
        ),
        "recommendation": (
            "Never accept a loan with automatic rollover. If you're considering a payday "
            "loan, contact a nonprofit credit counselor (NFCC.org) for alternatives."
        ),
    },
    "Variable Interest Rate (No Cap)": {
        "explanation": (
            "Your interest rate can rise at any time with no limit. Your monthly payment "
            "could double or triple if market rates increase, making the loan unaffordable."
        ),
        "recommendation": (
            "Ask for a rate cap in writing (e.g., 'rate cannot exceed X%'). If there's "
            "no cap, consider whether you can afford the loan at the maximum possible rate."
        ),
    },
    "Single-Premium Credit Insurance": {
        "explanation": (
            "A large insurance premium is added to your loan upfront and you pay interest "
            "on it for the entire loan term. This dramatically increases the real cost of "
            "the loan while providing minimal benefit."
        ),
        "recommendation": (
            "Decline this product. If you want credit protection, buy term life or "
            "disability insurance separately — it will almost always be cheaper."
        ),
    },
    "Hidden Origination / Processing Fees": {
        "explanation": (
            "Fees are buried in the contract that aren't prominently disclosed. These "
            "can add hundreds or thousands of dollars to your loan cost without being "
            "reflected clearly in the advertised rate."
        ),
        "recommendation": (
            "Request a full fee schedule in writing before signing. Under TILA (Truth in "
            "Lending Act), lenders must disclose all fees in the APR calculation."
        ),
    },
    "Negative Amortization": {
        "explanation": (
            "Your minimum payment doesn't cover the interest owed, so unpaid interest "
            "is added to your principal. You can make every payment on time and still "
            "owe more than you originally borrowed."
        ),
        "recommendation": (
            "Ask for an amortization schedule showing your balance at each payment. "
            "If the balance grows over time, this is negative amortization — avoid it."
        ),
    },
    "Acceleration Clause (Aggressive)": {
        "explanation": (
            "If you miss even one payment, the entire remaining balance becomes "
            "immediately due. The lender doesn't have to give you time to catch up — "
            "they can immediately move to collect or foreclose."
        ),
        "recommendation": (
            "Ask whether the lender offers a cure period (time to fix a missed payment "
            "before acceleration). A 30-day cure period is standard in most fair loans."
        ),
    },
    "Late Payment Fee": {
        "explanation": (
            "A fee charged when payment is received after the due date. While common, "
            "the fee amount and grace period vary widely. Excessive late fees are a "
            "marker of predatory lending."
        ),
        "recommendation": (
            "Note the grace period (how many days after due date) and the fee amount. "
            "Any late fee above $30 or more than 5% of the payment is worth questioning."
        ),
    },
    "Cross-Default Clause": {
        "explanation": (
            "If you default on any other loan — even a credit card with a different "
            "lender — this lender can declare you in default too, even if you're paying "
            "them on time."
        ),
        "recommendation": (
            "Understand all your current debts before signing. If you have other loans "
            "at risk of default, this clause could trigger a cascade of defaults."
        ),
    },
    "Unilateral Contract Modification": {
        "explanation": (
            "The lender can change the terms of your loan at any time — raising the rate, "
            "adding fees, changing repayment terms — without your consent."
        ),
        "recommendation": (
            "This clause should not exist in any fair loan. Ask for it to be removed or "
            "replaced with language requiring 30 days' notice and your written consent."
        ),
    },
    "Yield Spread Premium": {
        "explanation": (
            "The loan broker is being paid by the lender to give you a higher interest "
            "rate than you actually qualify for. This is a hidden conflict of interest "
            "that costs you money over the life of the loan."
        ),
        "recommendation": (
            "Ask your broker directly: 'Are you receiving a yield spread premium on this "
            "loan?' They are legally required to disclose this. Get a second quote."
        ),
    },
    "Generic Predatory Clause": {
        "explanation": (
            "The AI flagged this section as potentially harmful based on its language "
            "and structure. It may not be in your best interest as a borrower."
        ),
        "recommendation": (
            "Have a qualified attorney or HUD-approved housing counselor review this "
            "section before signing."
        ),
    },
}


def explain_clause(clause_type: str) -> dict:
    """Return the explanation dict for a given clause type."""
    return CLAUSE_EXPLANATIONS.get(clause_type, CLAUSE_EXPLANATIONS["Generic Predatory Clause"])