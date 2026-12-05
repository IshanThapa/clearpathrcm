"""Static marketing content. Edit here to change what the service pages say."""

SERVICES = {
    "ar-management": {
        "slug": "ar-management",
        "icon": "trend",
        "name": "AR Management",
        "title": "Accounts Receivable (AR) Management",
        "tagline": "Recover aged claims and shorten your days in AR.",
        "summary": (
            "Our AR specialists work every open claim by payer and aging bucket, chase "
            "down unpaid and underpaid balances, and fix the root causes so the same "
            "problems don't come back next month."
        ),
        "features": [
            ("Aged AR recovery", "Systematic follow-up on 0–30, 31–60, 61–90, 91–120 and 120+ day buckets, prioritized by dollar value and timely-filing risk."),
            ("Denial management & appeals", "Root-cause categorization of CARC/RARC codes, corrected claims, and written appeals with supporting clinical documentation."),
            ("Insurance follow-up", "Payer calls and portal checks for Medicare, Medicaid, Medicare Advantage and commercial plans to resolve stalled claims."),
            ("Underpayment detection", "Paid amounts compared against your contracted fee schedules to flag and recover short payments."),
            ("Credit balance resolution", "Overpayments researched and refunded within payer and state timelines to keep you compliant."),
            ("Patient AR", "Clear statements, payment-plan support and courteous follow-up that protects the patient relationship."),
        ],
        "kpis": [("Days in AR", "< 35"), ("AR over 90 days", "< 15%"), ("Net collection rate", "95%+")],
    },
    "medical-billing": {
        "slug": "medical-billing",
        "icon": "file",
        "name": "Medical Billing",
        "title": "End-to-End Medical Billing",
        "tagline": "Clean claims out the door, payments posted accurately.",
        "summary": (
            "From eligibility checks before the visit to the final zero balance, we run "
            "the billing cycle inside your existing practice-management system or EHR."
        ),
        "features": [
            ("Eligibility & benefits verification", "Coverage, copays, deductibles and referral requirements confirmed before the patient arrives."),
            ("Prior authorization", "Authorizations requested and tracked so procedures and imaging aren't denied after the fact."),
            ("Charge entry & claim scrubbing", "Charges captured from encounters and scrubbed against payer edits before submission."),
            ("Electronic claim submission", "837P and 837I claims submitted through your clearinghouse, with rejections worked same-day."),
            ("Payment posting", "ERA/835 and paper EOB posting with contractual adjustments, secondary billing and variance flagging."),
            ("Reporting", "Monthly dashboards covering charges, collections, denials and AR aging by payer and provider."),
        ],
        "kpis": [("First-pass clean-claim rate", "95%+"), ("Charge lag", "< 48 hrs"), ("Rejections worked", "Same day")],
    },
    "medical-coding": {
        "slug": "medical-coding",
        "icon": "code",
        "name": "Medical Coding",
        "title": "Certified Medical Coding",
        "tagline": "Accurate codes that hold up to payers and auditors.",
        "summary": (
            "Credentialed coders assign diagnosis and procedure codes from your clinical "
            "documentation, following current guidelines and payer policies."
        ),
        "features": [
            ("ICD-10-CM / PCS", "Diagnosis coding to the highest specificity supported by documentation, plus inpatient procedure coding."),
            ("CPT & HCPCS Level II", "Procedure, supply and drug coding with correct units and modifiers."),
            ("E/M level assignment", "Office and hospital E/M visits leveled by medical decision-making or time under current AMA guidelines."),
            ("NCCI & MUE edits", "Code pairs and units checked against CMS edits before claims go out."),
            ("Risk adjustment (HCC)", "HCC capture and validation for Medicare Advantage and value-based contracts."),
            ("Coding audits & education", "Pre- and post-bill audits with provider feedback on documentation gaps."),
        ],
        "kpis": [("Coding accuracy target", "95%+"), ("Turnaround", "24–48 hrs"), ("Code sets", "ICD-10, CPT, HCPCS")],
    },
}

SERVICE_CHOICES = {
    "ar-management": "AR management",
    "medical-billing": "Medical billing",
    "medical-coding": "Medical coding",
    "full-rcm": "Full revenue cycle (all of the above)",
    "audit": "Free AR / coding audit",
    "other": "Something else",
}

SPECIALTIES = [
    "Primary care", "Internal medicine", "Cardiology", "Orthopedics", "Radiology",
    "Behavioral health", "Physical therapy", "Pediatrics", "Gastroenterology",
    "Urgent care", "Anesthesiology", "Laboratory", "Dermatology", "OB/GYN",
    "Oncology", "Ambulatory surgery centers",
]

PROCESS = [
    ("Assess", "We review a sample of your AR, denials and coding to find where revenue is leaking."),
    ("Onboard", "Secure access is set up in your EHR/PM system and clearinghouse under a signed BAA."),
    ("Execute", "Your dedicated team bills, codes and works AR daily against agreed turnaround times."),
    ("Report", "Monthly KPI reviews show exactly what was recovered and what's being fixed upstream."),
]

FAQS = [
    ("Do you sign a Business Associate Agreement (BAA)?",
     "Yes. We sign a BAA with every client before we access any protected health information (PHI)."),
    ("Which EHR and practice-management systems do you work in?",
     "We work inside the system you already use — including athenahealth, eClinicalWorks, NextGen, "
     "Epic, Cerner/Oracle Health, AdvancedMD, Kareo/Tebra and DrChrono — so there's no data migration."),
    ("Can you take over just our old AR?",
     "Yes. Many clients start with an aged-AR cleanup project and later move to full billing or coding."),
    ("How is pricing structured?",
     "Billing and AR are typically a percentage of collections; coding is usually per chart or per hour. "
     "We'll quote after a free assessment of your volume and payer mix."),
    ("Who are your coders?",
     "Our coders hold industry credentials such as AAPC CPC/CRC or AHIMA CCS, and complete annual "
     "HIPAA and coding-update training."),
    ("How quickly can we get started?",
     "Most practices are fully onboarded within two to three weeks of signing."),
]
