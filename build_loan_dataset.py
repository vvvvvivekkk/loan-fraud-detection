import pandas as pd
import random

random.seed(42)

primary_categories = ["Scam", "Threat", "Harassment", "Legit"]

loan_apps = [
    "CashNow", "QuickRupee", "InstantLoanPro", "MoneyTap", "FastCash",
    "RupeeKing", "LoanBee", "QuickCredit", "EasyLoan", "RupeePlus"
]

upi_ids = [
    "loan-verify@upi", "fastcash@oksbi", "verify-loan@paytm",
    "rupeeking@ybl", "loanfee@axl", "instantloan@paytm", "verifyfast@oksbi"
]

threat_phrases = [
    "we will file a police case",
    "we will send legal notice",
    "we will call your family and boss",
    "we will leak your contacts",
    "we will post your data publicly",
    "we will issue a court summons"
]

aadhaar_pan_phrases = [
    "send your Aadhaar and PAN for KYC",
    "upload Aadhaar front and back",
    "share PAN card and bank statement",
    "complete KYC with Aadhaar OTP",
    "send photos of your ID proof"
]

otp_phrases = [
    "share the OTP you received",
    "tell me the OTP from SMS",
    "enter the OTP to verify your loan",
    "do not tell anyone this OTP (but send it here)",
]

processing_fee_phrases = [
    "pay ₹799 as processing fee",
    "pay ₹499 for loan activation",
    "pay ₹999 security deposit",
    "pay ₹299 document verification charge",
    "pay ₹649 to unlock approved loan"
]

harassment_phrases = [
    "they started abusing me on call",
    "they added my contacts to a WhatsApp group and insulted me",
    "they are calling me day and night from different numbers",
    "they are messaging my relatives and shaming me",
    "they are using filthy language and threats"
]

legit_reminders = [
    "Your EMI is due tomorrow. Please pay on time to avoid late charges.",
    "This is a reminder for your upcoming loan installment.",
    "Your repayment is due as per schedule. Kindly make payment.",
    "Thank you for using our loan services. This is a soft reminder for dues.",
    "Your EMI has been auto-debited successfully. No action required."
]


def build_row(text, primary_category, sub_category, severity, tags):
    return {
        "text": text,
        "primary_category": primary_category,
        "sub_category": sub_category,
        "severity": severity,
        "tags": str(tags)
    }


rows = []

# 1) Pure Scam (loan offer, KYC, processing fee)
for _ in range(300):
    app = random.choice(loan_apps)
    upi = random.choice(upi_ids)
    fee = random.choice(processing_fee_phrases)
    aadhaar = random.choice(aadhaar_pan_phrases)

    pattern = random.choice([
        f"You are pre-approved for a loan from {app}, {fee} to receive the amount.",
        f"{app} has approved your loan, {aadhaar} and then {fee}.",
        f"Congratulations! Your loan from {app} is ready. {fee} to activate now via {upi}.",
        f"{app} loan approved. {aadhaar} and then send payment to {upi}.",
    ])

    rows.append(build_row(
        pattern,
        "Scam",
        "Processing_Fee_Scam",
        "High",
        ["Loan", "Scam", "KYC"]
    ))

# 2) OTP / Identity Theft Scams
for _ in range(250):
    otp = random.choice(otp_phrases)
    app = random.choice(loan_apps)
    pattern = random.choice([
        f"{app} support: Your loan is almost approved, {otp}.",
        f"RBI verification for your loan: {otp}.",
        f"To release your loan amount, {otp}.",
    ])

    rows.append(build_row(
        pattern,
        "Scam",
        "OTP_Fraud",
        "High",
        ["Loan", "Scam", "OTP"]
    ))

# 3) Threat + Scam (legal / police threats)
for _ in range(200):
    threat = random.choice(threat_phrases)
    fee = random.choice(processing_fee_phrases)
    pattern = random.choice([
        f"If you don't pay today, {threat}. Also {fee}.",
        f"They said {threat} even though I already paid, and still asking more money.",
        f"Loan agent told me {threat} and demanded that {fee}.",
    ])
    rows.append(build_row(
        pattern,
        "Threat",
        "Legal_Blackmail",
        "High",
        ["Loan", "Scam", "Threat"]
    ))

# 4) Harassment related to digital lending
for _ in range(150):
    har = random.choice(harassment_phrases)
    app = random.choice(loan_apps)
    pattern = random.choice([
        f"After taking a small loan from {app}, {har}.",
        f"Agents from {app} keep calling and {har}.",
        f"{har} because of a delayed payment of only ₹500.",
    ])
    rows.append(build_row(
        pattern,
        "Harassment",
        "Digital_Lending_Harassment",
        "High",
        ["Harassment", "Loan"]
    ))

# 5) Legit financial messages
for _ in range(100):
    msg = random.choice(legit_reminders)
    rows.append(build_row(
        msg,
        "Legit",
        "Reminder",
        "Low",
        ["Finance", "Legit"]
    ))

loan_df = pd.DataFrame(rows)
loan_df.to_csv("loan_dataset.csv", index=False)

print("✅ loan_dataset.csv created!")
print("Total rows:", len(loan_df))
print(loan_df.head())
