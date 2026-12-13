"""
Legal Knowledge Base, FAQ Dataset, Fact Lexicon, and IF-THEN Production Rules
for the Legal FAQ Advisory System Using Forward Chaining Inference Engine.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List
import pandas as pd


CATEGORIES: List[Dict[str, str]] = [
    {
        "id": "constitutional",
        "name": "Constitutional Law",
        "icon": "🏛️",
        "tagline": "Fundamental Rights, Equality & Writ Remedies",
        "description": (
            "Covers core constitutional protections including equality before law, "
            "freedom of speech, due process, privacy rights, and judicial remedies."
        ),
        "accent": "#1E40AF",
    },
    {
        "id": "criminal",
        "name": "Criminal Law",
        "icon": "⚖️",
        "tagline": "FIR, Arrest Safeguards, Bail & Offences",
        "description": (
            "Explains rights during police investigation, filing an FIR, bail "
            "principles, self-defence, and criminal procedure safeguards."
        ),
        "accent": "#1D4ED8",
    },
    {
        "id": "cybercrime",
        "name": "Cybercrime and Cybersecurity Law",
        "icon": "🛡️",
        "tagline": "Online Fraud, Phishing, Identity Theft & Data Privacy",
        "description": (
            "Guides users on unauthorized digital transactions, phishing, social media "
            "impersonation, cyberbullying, and digital evidence preservation."
        ),
        "accent": "#0369A1",
    },
    {
        "id": "consumer",
        "name": "Consumer Protection",
        "icon": "🛒",
        "tagline": "Defective Goods, Refunds, E-Commerce & Service Deficiency",
        "description": (
            "Addresses consumer rights against defective products, misleading ads, "
            "e-commerce disputes, warranty refusals, and unfair trade practices."
        ),
        "accent": "#0F766E",
    },
    {
        "id": "womens_rights",
        "name": "Women's Rights",
        "icon": "👩🏽‍⚖️",
        "tagline": "Workplace Safety, Domestic Protection & Equal Opportunity",
        "description": (
            "Covers protection against domestic violence, workplace harassment, "
            "maternity benefits, equal pay, and legal aid mechanisms."
        ),
        "accent": "#7C3AED",
    },
    {
        "id": "labour",
        "name": "Labour Law",
        "icon": "👷",
        "tagline": "Wages, Termination, Contracts & Safe Workplaces",
        "description": (
            "Explains unpaid wage claims, wrongful termination, notice periods, "
            "working hours, workplace injury compensation, and employment contracts."
        ),
        "accent": "#B45309",
    },
    {
        "id": "property",
        "name": "Property Law",
        "icon": "🏠",
        "tagline": "Title Deeds, Tenancy Disputes, Eviction & Encroachment",
        "description": (
            "Covers landlord-tenant rights, security deposits, illegal eviction, "
            "property registration, boundary disputes, and inheritance title basics."
        ),
        "accent": "#047857",
    },
    {
        "id": "family",
        "name": "Family Law",
        "icon": "👨‍👩‍👧‍👦",
        "tagline": "Marriage, Divorce, Child Custody & Maintenance",
        "description": (
            "Provides educational information on marriage registration, mutual and "
            "contested divorce, spousal maintenance, child custody, and mediation."
        ),
        "accent": "#BE185D",
    },
]

CATEGORY_NAMES: List[str] = [c["name"] for c in CATEGORIES]


FAQS: List[Dict] = [
    # 1. Constitutional Law
    {
        "id": "FAQ-CON-01",
        "category": "Constitutional Law",
        "question": "What are Fundamental Rights and when can a citizen seek constitutional remedies?",
        "answer": (
            "Fundamental Rights are core human and civil freedoms guaranteed by a constitution "
            "(such as equality before the law, freedom of expression, protection of life and "
            "personal liberty, and freedom of religion). When a state authority or public body "
            "unlawfully infringes these rights, an affected individual may petition constitutional "
            "courts for writs such as Habeas Corpus, Mandamus, Prohibition, Certiorari, or Quo Warranto."
        ),
        "key_principles": ["Right to Equality", "Personal Liberty & Due Process", "Constitutional Writs"],
        "action_steps": [
            "Document the government order, notice, or action that infringed the right.",
            "Exhaust available administrative appeals where required, or seek urgent writ relief.",
            "Consult a qualified constitutional/public-law advocate for court jurisdiction.",
        ],
        "keywords": ["fundamental rights", "constitution", "writ", "equality", "liberty", "state action"],
    },
    {
        "id": "FAQ-CON-02",
        "category": "Constitutional Law",
        "question": "Does the Right to Freedom of Speech allow unlimited expression?",
        "answer": (
            "Freedom of speech and expression protects open public debate, press freedom, and "
            "dissent, but it is subject to reasonable legal restrictions. Most constitutional "
            "systems permit proportionate limits relating to public order, national security, "
            "defamation, incitement to violence, and contempt of court."
        ),
        "key_principles": ["Freedom of Expression", "Reasonable Restrictions", "Proportionality Test"],
        "action_steps": [
            "Distinguish protected opinion/criticism from unlawful defamation or incitement.",
            "Review any takedown or restriction notice for legal authority and proportionality.",
            "Seek legal counsel if speech-related notices or charges appear overbroad.",
        ],
        "keywords": ["freedom of speech", "expression", "censorship", "defamation", "reasonable restrictions"],
    },
    {
        "id": "FAQ-CON-03",
        "category": "Constitutional Law",
        "question": "What does 'Equality Before the Law' mean in everyday situations?",
        "answer": (
            "Equality before the law means that no person is above the law and public authorities "
            "cannot arbitrarily discriminate on protected grounds such as religion, race, caste, "
            "sex, or place of birth. Reasonable classification is permitted only when it is "
            "non-arbitrary and connected to a legitimate public objective."
        ),
        "key_principles": ["Non-Discrimination", "Anti-Arbitrariness", "Equal Protection"],
        "action_steps": [
            "Gather comparative evidence showing disparate or arbitrary official treatment.",
            "Request written reasons for any adverse public-sector decision.",
            "Challenge arbitrary discrimination through departmental grievance cells or courts.",
        ],
        "keywords": ["equality", "discrimination", "arbitrary", "article 14", "equal protection"],
    },
    {
        "id": "FAQ-CON-04",
        "category": "Constitutional Law",
        "question": "Is the Right to Privacy protected under Constitutional Law?",
        "answer": (
            "Modern constitutional jurisprudence broadly recognizes privacy—including bodily "
            "autonomy, personal communications, and informational privacy—as an integral part of "
            "personal liberty and human dignity. Any state intrusion into privacy generally must "
            "be backed by valid law, a legitimate aim, and proportionality."
        ),
        "key_principles": ["Informational Privacy", "Bodily Autonomy", "Lawful & Proportionate Intrusion"],
        "action_steps": [
            "Verify whether any surveillance or data demand is backed by statutory authority.",
            "Preserve copies of notices or unauthorized data disclosures.",
            "Raise privacy complaints before statutory regulators or constitutional courts.",
        ],
        "keywords": ["privacy", "surveillance", "personal data", "dignity", "liberty"],
    },
    {
        "id": "FAQ-CON-05",
        "category": "Constitutional Law",
        "question": "What is Public Interest Litigation (PIL) and who can file it?",
        "answer": (
            "Public Interest Litigation allows a public-spirited individual or organization to "
            "approach constitutional courts on behalf of disadvantaged groups or to address "
            "broad public harms (such as environmental degradation, prison conditions, or "
            "systemic rights violations) where affected persons cannot easily sue themselves."
        ),
        "key_principles": ["Relaxed Standing (Locus Standi)", "Collective Public Remedy", "Good Faith Requirement"],
        "action_steps": [
            "Ensure the issue involves genuine public interest rather than private gain.",
            "Compile verified facts, official data, and prior representations to authorities.",
            "Consult a public-interest lawyer to draft and file the petition properly.",
        ],
        "keywords": ["pil", "public interest litigation", "high court", "supreme court", "public harm"],
    },

    # 2. Criminal Law
    {
        "id": "FAQ-CRM-01",
        "category": "Criminal Law",
        "question": "What is an FIR and what can someone do if police refuse to register it?",
        "answer": (
            "A First Information Report (FIR) is the formal written record prepared by police "
            "when they receive information about a cognizable (serious) offence. If a local "
            "station refuses to register a cognizable complaint, the complainant may escalate "
            "the written complaint to a senior police officer (such as the Superintendent of Police) "
            "or approach a Magistrate to seek a direction for registration."
        ),
        "key_principles": ["Cognizable vs Non-Cognizable Offence", "Zero FIR Concept", "Magisterial Oversight"],
        "action_steps": [
            "Submit a clear, dated written complaint detailing facts, witnesses, and evidence.",
            "Obtain a stamped receipt or acknowledgment number for your submission.",
            "If refused, send the complaint to a senior police officer and consult a lawyer about approaching a Magistrate.",
        ],
        "keywords": ["fir", "police", "refuse", "complaint", "cognizable", "magistrate", "station"],
    },
    {
        "id": "FAQ-CRM-02",
        "category": "Criminal Law",
        "question": "What are a person's fundamental rights if arrested or detained by police?",
        "answer": (
            "An arrested person has the right to be informed of the grounds of arrest, the right "
            "to consult and be defended by a legal practitioner (including free legal aid if unable "
            "to afford counsel), protection against self-incrimination and custodial torture, "
            "medical examination, and prompt production before a Magistrate within the statutory "
            "time limit (commonly 24 hours excluding travel time)."
        ),
        "key_principles": ["Grounds of Arrest", "Right to Counsel", "Production Before Magistrate"],
        "action_steps": [
            "Ask politely for the arresting officer's identity and the specific grounds of arrest.",
            "Request immediate notification to a family member or friend and contact a lawyer.",
            "Do not sign blank papers; report any custodial mistreatment to the Magistrate.",
        ],
        "keywords": ["arrest", "detained", "police custody", "lawyer", "bail", "rights of arrested"],
    },
    {
        "id": "FAQ-CRM-03",
        "category": "Criminal Law",
        "question": "What is the difference between Bailable and Non-Bailable offences?",
        "answer": (
            "In a bailable offence, release on bail is generally a legal right upon furnishing "
            "required bail bonds or sureties. In a non-bailable offence, bail is not automatic "
            "and is decided by the court after weighing factors such as gravity of the charge, "
            "flight risk, witness tampering risk, and strength of prima facie evidence."
        ),
        "key_principles": ["Right to Bail (Bailable)", "Judicial Discretion (Non-Bailable)", "Anticipatory Bail"],
        "action_steps": [
            "Identify the exact statutory sections listed in the FIR or charge sheet.",
            "Contact a criminal defense advocate promptly to apply for regular or anticipatory bail.",
            "Prepare identity, residence, and surety documentation for bail conditions.",
        ],
        "keywords": ["bail", "bailable", "non-bailable", "anticipatory bail", "surety", "jail"],
    },
    {
        "id": "FAQ-CRM-04",
        "category": "Criminal Law",
        "question": "When does the legal right of self-defence (private defence) apply?",
        "answer": (
            "Criminal law generally permits a person to use reasonable and proportionate force "
            "to defend themselves, another person, or property against an imminent unlawful "
            "attack when immediate help from public authorities is unavailable. Force must stop "
            "once the danger ceases and must not exceed what is necessary."
        ),
        "key_principles": ["Imminent Threat", "Proportionality of Force", "No Retaliation"],
        "action_steps": [
            "Prioritize escaping danger and contacting emergency services immediately.",
            "Preserve medical records, witness contacts, and CCTV footage if an incident occurred.",
            "Consult a lawyer before giving detailed statements in contested incidents.",
        ],
        "keywords": ["self defence", "private defence", "assault", "attack", "threat", "force"],
    },
    {
        "id": "FAQ-CRM-05",
        "category": "Criminal Law",
        "question": "What is Criminal Defamation and how does it differ from Civil Defamation?",
        "answer": (
            "Defamation involves publishing a false statement that harms another person's "
            "reputation. Civil defamation seeks monetary damages or an injunction, whereas "
            "criminal defamation (where applicable in a jurisdiction) treats intentional "
            "reputation harm as a punishable offence, subject to defences like truth in the "
            "public interest and fair comment."
        ),
        "key_principles": ["False Statement of Fact", "Publication to Third Party", "Truth & Fair Comment Defences"],
        "action_steps": [
            "Capture dated screenshots, URLs, or printed copies of the allegedly defamatory statement.",
            "Send a formal legal notice seeking retraction before escalating litigation.",
            "Evaluate truth, privilege, and jurisdiction rules with a qualified advocate.",
        ],
        "keywords": ["defamation", "libel", "slander", "reputation", "false allegation"],
    },

    # 3. Cybercrime and Cybersecurity Law
    {
        "id": "FAQ-CYB-01",
        "category": "Cybercrime and Cybersecurity Law",
        "question": "What should I do immediately after an online financial scam or unauthorized bank transfer?",
        "answer": (
            "Immediate action during the 'golden hour' significantly improves the chance of "
            "freezing stolen funds before fraudsters withdraw them. Contact your bank or payment "
            "provider right away to block cards/UPI/net-banking and raise a fraud dispute, report "
            "the incident to the national cybercrime helpline/portal (e.g., 1930 / cybercrime.gov.in "
            "in India, or your country's cybercrime unit), and preserve all digital transaction evidence."
        ),
        "key_principles": ["Golden Hour Reporting", "Bank Liability & Zero-Liability Rules", "Digital Evidence Preservation"],
        "action_steps": [
            "Call your bank's official fraud helpline immediately to block compromised accounts/cards.",
            "File a cybercrime complaint with transaction IDs, UTR numbers, and recipient account details.",
            "Save screenshots of SMS alerts, phishing links, caller numbers, and chat logs without altering them.",
        ],
        "keywords": ["online scam", "financial fraud", "unauthorized transfer", "upi", "bank fraud", "otp", "phishing"],
    },
    {
        "id": "FAQ-CYB-02",
        "category": "Cybercrime and Cybersecurity Law",
        "question": "How is identity theft or social media account impersonation legally addressed?",
        "answer": (
            "Creating fake profiles, impersonating someone online, or misusing another person's "
            "login credentials, Aadhaar/national ID, or photographs constitutes cyber identity theft "
            "and cheating by personation. Victims can report the impersonation to the platform "
            "for takedown and file a cybercrime complaint with URLs and evidence."
        ),
        "key_principles": ["Identity Theft", "Cheating by Personation", "Platform Takedown Obligations"],
        "action_steps": [
            "Screenshot the fake profile URL, posts, and messages sent to contacts.",
            "Report the profile via the platform's official impersonation/grievance channel.",
            "Warn contacts not to send money and file a cybercrime complaint if fraud or harassment occurs.",
        ],
        "keywords": ["identity theft", "fake profile", "impersonation", "hacked account", "social media"],
    },
    {
        "id": "FAQ-CYB-03",
        "category": "Cybercrime and Cybersecurity Law",
        "question": "What legal protections exist against cyberbullying, online stalking, and non-consensual image sharing?",
        "answer": (
            "Repeated online harassment, cyberstalking, blackmail (sextortion), and sharing private "
            "intimate images without consent are serious criminal and cyber offences. Platforms "
            "are generally required to act swiftly on non-consensual intimate imagery notices, and "
            "law enforcement can trace perpetrators using IP logs and digital forensics."
        ),
        "key_principles": ["Online Privacy Violation", "Cyberstalking Offence", "Expedited Content Removal"],
        "action_steps": [
            "Do not pay extortion demands; preserve messages, usernames, and profile links.",
            "Use platform safety reporting and national cybercrime portals for urgent takedown.",
            "Seek local police/cyber cell assistance and specialized support helplines.",
        ],
        "keywords": ["cyberbullying", "stalking", "blackmail", "extortion", "intimate images", "harassment online"],
    },
    {
        "id": "FAQ-CYB-04",
        "category": "Cybercrime and Cybersecurity Law",
        "question": "How should digital evidence be preserved so it remains valid in legal proceedings?",
        "answer": (
            "Digital records—such as emails, chats, bank logs, and CCTV—are fragile and easily "
            "contested if altered. Keeping original devices, preserving metadata/email headers, "
            "avoiding forwarding or editing files, and obtaining certified electronic evidence "
            "certificates where required helps preserve admissibility."
        ),
        "key_principles": ["Chain of Custody", "Original Metadata Preservation", "Electronic Evidence Certification"],
        "action_steps": [
            "Keep the original device and original files intact; export full chat/email headers.",
            "Record exact dates, times, URLs, and phone numbers in a contemporaneous log.",
            "Consult cyber investigators or legal counsel before wiping or resetting affected devices.",
        ],
        "keywords": ["digital evidence", "screenshot", "metadata", "admissible", "forensics", "logs"],
    },
    {
        "id": "FAQ-CYB-05",
        "category": "Cybercrime and Cybersecurity Law",
        "question": "What are my rights if a company suffers a data breach exposing my personal information?",
        "answer": (
            "Data protection laws typically require organizations collecting personal data to "
            "maintain reasonable security safeguards and notify authorities or affected users "
            "of significant breaches. Individuals may seek redress, correction/erasure, or "
            "compensation where negligent security causes demonstrable harm."
        ),
        "key_principles": ["Reasonable Security Safeguards", "Breach Notification", "Data Principal Rights"],
        "action_steps": [
            "Change passwords immediately and enable multi-factor authentication on affected accounts.",
            "Monitor financial statements and credit reports for suspicious activity.",
            "File a written grievance with the company's Data Protection / Grievance Officer.",
        ],
        "keywords": ["data breach", "personal data", "leak", "cybersecurity", "privacy", "password"],
    },

    # 4. Consumer Protection
    {
        "id": "FAQ-CON-06",
        "category": "Consumer Protection",
        "question": "What can a consumer do when a seller refuses to refund or replace a defective product?",
        "answer": (
            "Consumers have the right to safe goods of promised quality, transparent pricing, and "
            "redress against defective products or unfair 'no refund' policies that violate "
            "statutory rights. If a seller or manufacturer refuses repair, replacement, or refund "
            "for a genuine defect, you can file a formal complaint and approach a Consumer Dispute "
            "Redressal Commission or consumer helpline."
        ),
        "key_principles": ["Right to Redressal", "Defective Goods Liability", "Unfair Trade Practice"],
        "action_steps": [
            "Keep the tax invoice, warranty card, packaging photos, and defect video.",
            "Send a written complaint/email to customer care giving a clear deadline (e.g., 7-15 days).",
            "Escalate to the National Consumer Helpline or file an online consumer commission complaint.",
        ],
        "keywords": ["defective product", "refund", "replacement", "warranty", "seller refused", "consumer"],
    },
    {
        "id": "FAQ-CON-07",
        "category": "Consumer Protection",
        "question": "Are e-commerce marketplaces responsible for fake products or non-delivery?",
        "answer": (
            "E-commerce rules require platforms and sellers to disclose accurate product details, "
            "seller identity, return/refund policies, and grievance officer contacts. Misleading "
            "listings, counterfeit goods, or unfulfilled paid orders constitute deficiency in "
            "service or unfair trade practice, enabling refund and compensation claims."
        ),
        "key_principles": ["E-Commerce Transparency", "Deficiency in Service", "Grievance Officer Mechanism"],
        "action_steps": [
            "Raise a ticket within the platform's return window and retain screenshots of the listing.",
            "Escalate to the platform's Grievance Officer if standard support fails.",
            "Initiate a bank/card chargeback if paid by card and file a consumer grievance.",
        ],
        "keywords": ["ecommerce", "online shopping", "fake product", "non-delivery", "order", "marketplace"],
    },
    {
        "id": "FAQ-CON-08",
        "category": "Consumer Protection",
        "question": "What constitutes a 'Deficiency in Service' by a service provider?",
        "answer": (
            "Deficiency in service refers to any fault, imperfection, shortcoming, or inadequacy "
            "in the quality, nature, or manner of performance required by law or contract—for "
            "example, unjustified insurance claim rejection, telecom overbilling, delayed airline "
            "refunds, or negligent professional/repair services."
        ),
        "key_principles": ["Contractual & Statutory Duty of Care", "Compensation for Loss", "Ombudsman Remedies"],
        "action_steps": [
            "Collect service agreements, receipts, and correspondence showing the lapse.",
            "Submit a formal grievance to the provider's nodal/ombudsman office.",
            "Approach sectoral regulators (banking/insurance/telecom) or a consumer forum.",
        ],
        "keywords": ["service deficiency", "insurance", "telecom", "airline", "overbilling", "service"],
    },
    {
        "id": "FAQ-CON-09",
        "category": "Consumer Protection",
        "question": "How are misleading advertisements and hidden charges regulated?",
        "answer": (
            "Advertisements that falsely describe a product's performance, conceal material terms, "
            "use deceptive 'dark patterns' at checkout, or lure buyers with false discounts are "
            "prohibited as misleading ads and unfair trade practices. Regulators can impose "
            "penalties, order corrective ads, and grant refunds."
        ),
        "key_principles": ["Truth in Advertising", "Prohibition of Dark Patterns", "Price Transparency"],
        "action_steps": [
            "Capture screenshots or recordings of the advertisement and checkout price breakdown.",
            "Report deceptive ads to consumer protection authorities or advertising standards bodies.",
            "Seek refund of hidden charges via grievance redressal or consumer forum.",
        ],
        "keywords": ["misleading ad", "hidden charges", "dark pattern", "false discount", "advertisement"],
    },
    {
        "id": "FAQ-CON-10",
        "category": "Consumer Protection",
        "question": "Do I always need a lawyer to file a consumer complaint?",
        "answer": (
            "Consumer commissions are designed to be accessible, low-cost, and citizen-friendly. "
            "Consumers can often file complaints online or in person without mandatory legal "
            "representation for straightforward disputes, though complex or high-value cases "
            "benefit from legal assistance."
        ),
        "key_principles": ["Accessible Redressal", "Online E-Filing", "Self-Representation Permitted"],
        "action_steps": [
            "Draft a concise timeline of events with invoice and communication exhibits.",
            "Calculate the exact refund, interest, and documented loss claimed.",
            "Use official online consumer portals to submit and track the complaint.",
        ],
        "keywords": ["consumer court", "file complaint", "consumer forum", "no lawyer", "e-daakhil"],
    },

    # 5. Women's Rights
    {
        "id": "FAQ-WOM-01",
        "category": "Women's Rights",
        "question": "What legal protections exist against sexual harassment at the workplace?",
        "answer": (
            "Workplace anti-harassment laws mandate that employers provide a safe working "
            "environment, set up an Internal Complaints Committee (ICC) when threshold employee "
            "counts are met (or use a district Local Committee for smaller workplaces), conduct "
            "confidential time-bound inquiries, and prohibit retaliation against complainants."
        ),
        "key_principles": ["Zero Tolerance for Harassment", "Internal/Local Complaints Committee", "Anti-Retaliation"],
        "action_steps": [
            "Record dates, locations, witnesses, and save offensive emails or messages.",
            "File a written complaint with the organization's ICC (or district Local Committee).",
            "Request interim protective measures such as transfer or leave during inquiry.",
        ],
        "keywords": ["workplace harassment", "sexual harassment", "posh", "icc", "hostile work", "women"],
    },
    {
        "id": "FAQ-WOM-02",
        "category": "Women's Rights",
        "question": "What remedies are available for domestic violence (physical, emotional, or economic abuse)?",
        "answer": (
            "Domestic violence protections cover not only physical violence, but also emotional, "
            "verbal, sexual, and economic abuse (such as withholding basic finances or forcing a "
            "woman out of her shared home). Courts can grant protection orders, residence orders, "
            "monetary relief, and temporary child custody."
        ),
        "key_principles": ["Right to Shared Household", "Protection & Residence Orders", "Economic & Emotional Abuse Coverage"],
        "action_steps": [
            "Prioritize immediate safety: contact emergency services or women's helplines (e.g., 181/112).",
            "Seek medical attention and retain injury/medical reports and abusive messages.",
            "Contact a Protection Officer, One Stop Centre, or legal aid lawyer for protection orders.",
        ],
        "keywords": ["domestic violence", "abuse", "husband", "dowry", "protection order", "shared household"],
    },
    {
        "id": "FAQ-WOM-03",
        "category": "Women's Rights",
        "question": "What are maternity benefit and job-security rights for working women?",
        "answer": (
            "Maternity protection laws grant eligible women paid maternity leave, medical bonuses "
            "where applicable, nursing breaks, crèche access in larger establishments, and strict "
            "protection against dismissal or disadvantageous service changes during pregnancy "
            "and maternity leave."
        ),
        "key_principles": ["Paid Maternity Leave", "Protection Against Dismissal", "Post-Leave Return Rights"],
        "action_steps": [
            "Review your employment contract and HR policy against statutory maternity mandates.",
            "Submit written maternity leave notice with medical certification.",
            "Escalate wrongful denial or termination to the Labour Commissioner or legal counsel.",
        ],
        "keywords": ["maternity leave", "pregnancy", "terminated", "working woman", "maternity benefit"],
    },
    {
        "id": "FAQ-WOM-04",
        "category": "Women's Rights",
        "question": "Do women have equal rights to ancestral and family property?",
        "answer": (
            "Modern succession laws increasingly recognize daughters as equal coparceners/heirs "
            "by birth alongside sons in ancestral/intestate family property, regardless of marital "
            "status, subject to specific personal law frameworks and valid wills."
        ),
        "key_principles": ["Equal Inheritance Rights", "Coparcenary Status", "Non-Discrimination by Gender"],
        "action_steps": [
            "Obtain copies of family property deeds, municipal records, and family tree details.",
            "Verify whether the property is self-acquired (with/without a will) or ancestral.",
            "Consult a property/family advocate before signing any relinquishment deed.",
        ],
        "keywords": ["inheritance", "ancestral property", "daughter right", "succession", "family property"],
    },
    {
        "id": "FAQ-WOM-05",
        "category": "Women's Rights",
        "question": "Are women entitled to free legal aid regardless of income in certain cases?",
        "answer": (
            "Under many legal aid frameworks (such as Legal Services Authorities), women and "
            "children are specifically eligible for free legal representation, court fee "
            "assistance, and legal advice through state or district legal aid clinics."
        ),
        "key_principles": ["Free Legal Aid Access", "Legal Services Authorities", "Support for Vulnerable Groups"],
        "action_steps": [
            "Approach your nearest District Legal Services Authority (DLSA) or legal aid clinic.",
            "Bring identity proof and a brief summary/documents of your legal issue.",
            "Request assignment of a panel advocate and mediation support if appropriate.",
        ],
        "keywords": ["free legal aid", "legal help", "dlsa", "woman legal aid", "advocate"],
    },

    # 6. Labour Law
    {
        "id": "FAQ-LAB-01",
        "category": "Labour Law",
        "question": "What can an employee do if an employer withholds earned salary or final settlement?",
        "answer": (
            "Earned wages are a legal entitlement, not a discretionary favour. Employers generally "
            "cannot withhold earned salary, overtime, or full-and-final settlement arbitrarily. "
            "Employees can issue a written demand, approach the Labour Commissioner/Inspector, "
            "or file a wage recovery claim."
        ),
        "key_principles": ["Timely Payment of Wages", "No Arbitrary Deductions", "Statutory Wage Recovery"],
        "action_steps": [
            "Preserve offer letter, payslips, attendance logs, bank statements, and resignation/relieving emails.",
            "Send a polite written demand/legal notice specifying exact unpaid dues and dates.",
            "File a complaint with the regional Labour Department or labour court.",
        ],
        "keywords": ["unpaid salary", "wages", "withheld", "final settlement", "employer", "payroll"],
    },
    {
        "id": "FAQ-LAB-02",
        "category": "Labour Law",
        "question": "What makes a termination 'Wrongful Termination' and what notice is required?",
        "answer": (
            "Wrongful termination occurs when dismissal violates an employment contract, "
            "statutory notice/retrenchment procedures, principles of natural justice (such as "
            "firing for alleged misconduct without an inquiry), or anti-discrimination/whistleblower "
            "protections."
        ),
        "key_principles": ["Contractual Notice / Pay in Lieu", "Natural Justice Inquiry", "Statutory Retrenchment Rules"],
        "action_steps": [
            "Request the termination reasons and order in writing.",
            "Review notice period, severance, and disciplinary clauses in your contract.",
            "Consult a labour lawyer or Labour Commissioner regarding reinstatement or compensation.",
        ],
        "keywords": ["wrongful termination", "fired", "dismissed", "notice period", "severance", "layoff"],
    },
    {
        "id": "FAQ-LAB-03",
        "category": "Labour Law",
        "question": "Are non-compete clauses after leaving a job always enforceable?",
        "answer": (
            "While confidentiality and trade-secret clauses remain binding after employment ends, "
            "broad post-employment non-compete clauses that prevent someone from earning a living "
            "in their profession are often strictly scrutinized or unenforceable as restraints "
            "on trade in many jurisdictions."
        ),
        "key_principles": ["Confidentiality Survival", "Restraint of Trade Limits", "Reasonableness Test"],
        "action_steps": [
            "Ensure you return all employer devices and never take proprietary files or client lists.",
            "Have a lawyer review the exact non-compete wording and jurisdiction.",
            "Separate legitimate NDA obligations from overbroad career restrictions.",
        ],
        "keywords": ["non-compete", "bond", "nda", "resign", "employment contract", "restraint"],
    },
    {
        "id": "FAQ-LAB-04",
        "category": "Labour Law",
        "question": "What are employees' rights regarding workplace safety and work-related injuries?",
        "answer": (
            "Employers owe a statutory duty to maintain safe equipment, protective gear, and "
            "healthy working conditions. If an employee suffers an injury or occupational disease "
            "arising out of and in the course of employment, they are typically entitled to "
            "medical treatment and statutory injury compensation."
        ),
        "key_principles": ["Occupational Safety Duty", "Workers' Compensation", "Accident Reporting"],
        "action_steps": [
            "Seek immediate medical care and ensure the incident is logged in the workplace register.",
            "Collect witness names, safety inspection photos, and hospital bills.",
            "Claim benefits under employee insurance schemes or file a compensation claim.",
        ],
        "keywords": ["workplace injury", "accident", "safety", "compensation", "factory", "hazard"],
    },
    {
        "id": "FAQ-LAB-05",
        "category": "Labour Law",
        "question": "What rules govern overtime pay and maximum working hours?",
        "answer": (
            "Labour statutes prescribe standard daily and weekly working hours, mandatory rest "
            "intervals, weekly holidays, and enhanced overtime wage rates for eligible workers "
            "asked to work beyond statutory limits."
        ),
        "key_principles": ["Standard Working Hours", "Overtime Premium Pay", "Mandatory Rest Days"],
        "action_steps": [
            "Keep personal records of login/logout timestamps, shifts, and manager instructions.",
            "Check applicable Shops & Establishments or Labour Code thresholds for your role.",
            "Raise discrepancies with HR first, then with the Labour Inspector if unresolved.",
        ],
        "keywords": ["overtime", "working hours", "shift", "weekly off", "extra hours"],
    },

    # 7. Property Law
    {
        "id": "FAQ-PRP-01",
        "category": "Property Law",
        "question": "Can a landlord evict a tenant abruptly without notice or lock them out?",
        "answer": (
            "No. Even when a lease expires or rent is disputed, a landlord generally cannot use "
            "force, cut essential utilities (water/electricity), or lock a tenant out without "
            "following due legal process and proper written notice under the tenancy agreement "
            "and local rent control laws."
        ),
        "key_principles": ["Due Process for Eviction", "Protection of Essential Utilities", "Written Notice Period"],
        "action_steps": [
            "Keep copies of the lease agreement, rent receipts, and utility bills.",
            "Document any illegal lockout or utility disconnection via photos/messages and notify police if threatened.",
            "Approach a Rent Authority or civil court for an injunction restoring possession/utilities.",
        ],
        "keywords": ["eviction", "landlord", "tenant", "lockout", "rent", "lease", "utilities"],
    },
    {
        "id": "FAQ-PRP-02",
        "category": "Property Law",
        "question": "What can a tenant do if a landlord unfairly withholds the security deposit?",
        "answer": (
            "A landlord may deduct only genuine unpaid rent, utility arrears, or damage beyond "
            "normal wear and tear—not routine painting or arbitrary fees unless specifically "
            "agreed. Unjustified withholding of a security deposit can be recovered via legal "
            "notice, rent authority complaint, or civil recovery suit."
        ),
        "key_principles": ["Normal Wear and Tear", "Itemized Deduction Proof", "Deposit Refund Obligation"],
        "action_steps": [
            "Take timestamped photos/videos of the premises during move-in and key handover.",
            "Request an itemized written breakdown of any proposed deductions.",
            "Send a formal demand notice before initiating rent-authority or civil proceedings.",
        ],
        "keywords": ["security deposit", "landlord", "tenant", "refund deposit", "deduction", "rental"],
    },
    {
        "id": "FAQ-PRP-03",
        "category": "Property Law",
        "question": "Why is registering a Sale Deed important when buying real estate?",
        "answer": (
            "An unregistered agreement to sell or power of attorney usually does not transfer "
            "legal ownership of immovable property. Executing and registering a proper Sale Deed "
            "after paying stamp duty creates valid public notice of title and protects the buyer "
            "against fraudulent double sales."
        ),
        "key_principles": ["Compulsory Registration", "Clear Title Verification", "Chain of Title"],
        "action_steps": [
            "Verify 30-year encumbrance certificates, tax receipts, and approved building plans.",
            "Never rely solely on unregistered agreements for final ownership transfer.",
            "Engage a property lawyer for title due diligence before paying large sums.",
        ],
        "keywords": ["sale deed", "registration", "buy property", "title", "stamp duty", "encumbrance"],
    },
    {
        "id": "FAQ-PRP-04",
        "category": "Property Law",
        "question": "How are boundary disputes or property encroachments resolved?",
        "answer": (
            "Encroachment occurs when a neighbour or third party builds over or occupies land "
            "belonging to another owner. Disputes are resolved using official survey maps, "
            "title deeds, municipal demarcation, mediation, or civil suits for injunction and "
            "recovery of possession."
        ),
        "key_principles": ["Official Survey & Demarcation", "Preventive Injunction", "Possessory Remedies"],
        "action_steps": [
            "Obtain certified revenue/survey maps and apply for official boundary demarcation.",
            "Send a written objection immediately so unauthorized construction does not progress.",
            "Seek an urgent temporary injunction from a civil court if construction is ongoing.",
        ],
        "keywords": ["encroachment", "boundary", "neighbour", "trespass", "land dispute", "survey"],
    },
    {
        "id": "FAQ-PRP-05",
        "category": "Property Law",
        "question": "What is the difference between a Will and Nomination in property or bank assets?",
        "answer": (
            "A nominee is generally a temporary custodian authorized to receive funds or manage "
            "assets after an account holder's death—not necessarily the ultimate legal owner. "
            "Ultimate ownership is governed by a valid Will or applicable succession laws."
        ),
        "key_principles": ["Nominee as Custodian", "Will vs Intestate Succession", "Probate / Succession Certificate"],
        "action_steps": [
            "Execute a clear, witnessed, and preferably registered Will for major assets.",
            "Keep nominations aligned with your Will to prevent family disputes.",
            "Consult a lawyer for probate or succession certificates where required.",
        ],
        "keywords": ["will", "nomination", "nominee", "inheritance", "succession", "estate"],
    },

    # 8. Family Law
    {
        "id": "FAQ-FAM-01",
        "category": "Family Law",
        "question": "What is the difference between Mutual Consent Divorce and Contested Divorce?",
        "answer": (
            "In a mutual consent divorce, both spouses agree to end the marriage and settle "
            "terms on alimony, custody, and assets amicably, making the process faster and less "
            "adversarial. In a contested divorce, one spouse petitions the family court based on "
            "recognized statutory grounds such as cruelty, desertion, or irretrievable breakdown "
            "(where applicable)."
        ),
        "key_principles": ["Mutual Settlement Agreement", "Statutory Grounds for Divorce", "Family Court Mediation"],
        "action_steps": [
            "Clarify financial, custody, and property arrangements clearly before filing.",
            "Consider court-annexed mediation to resolve terms amicably.",
            "Consult a family law advocate to understand cooling-off periods and jurisdiction.",
        ],
        "keywords": ["divorce", "mutual consent", "contested", "marriage", "separation", "family court"],
    },
    {
        "id": "FAQ-FAM-02",
        "category": "Family Law",
        "question": "How do courts decide Child Custody and Visitation rights?",
        "answer": (
            "The paramount legal standard in child custody decisions is the 'best interests and "
            "welfare of the child'—considering emotional stability, schooling, caregiving "
            "continuity, safety, and the child's wishes if mature enough. The non-custodial "
            "parent ordinarily retains structured visitation rights unless unsafe."
        ),
        "key_principles": ["Best Interests of the Child", "Visitation & Co-Parenting", "Welfare Over Financial Wealth"],
        "action_steps": [
            "Keep the child shielded from parental conflict and maintain school/health continuity.",
            "Document active caregiving involvement and safe living arrangements.",
            "Use mediation to craft a practical parenting and visitation schedule.",
        ],
        "keywords": ["child custody", "visitation", "guardianship", "child welfare", "parenting"],
    },
    {
        "id": "FAQ-FAM-03",
        "category": "Family Law",
        "question": "How are Spousal Maintenance (Alimony) and Child Support determined?",
        "answer": (
            "Courts assess maintenance based on both spouses' incomes, earning capacities, "
            "reasonable needs, standard of living during marriage, caregiving responsibilities, "
            "and dependents' expenses. Support may be interim (during proceedings) or permanent, "
            "and child support remains a shared parental obligation."
        ),
        "key_principles": ["Equitable Financial Support", "Interim vs Permanent Alimony", "Full Income Disclosure"],
        "action_steps": [
            "Compile accurate income proofs, bank statements, and household/childcare expense records.",
            "Seek interim maintenance early if facing immediate financial hardship.",
            "Ensure transparent financial affidavits in court proceedings.",
        ],
        "keywords": ["alimony", "maintenance", "child support", "financial support", "spouse"],
    },
    {
        "id": "FAQ-FAM-04",
        "category": "Family Law",
        "question": "Why is Marriage Registration important and what happens if a marriage isn't registered?",
        "answer": (
            "While many religious or customary marriages remain valid if properly solemnized, "
            "official marriage registration provides conclusive documentary proof required for "
            "visas, passports, joint bank accounts, insurance nominations, and spousal claims."
        ),
        "key_principles": ["Documentary Proof of Marriage", "Civil Registration", "Protection of Spousal Rights"],
        "action_steps": [
            "Apply at the local Marriage Registrar with ceremony photos, ID, age, and witness proofs.",
            "Store certified copies securely both physically and digitally.",
            "Seek legal guidance if delayed registration requires an affidavit.",
        ],
        "keywords": ["marriage registration", "marriage certificate", "spouse proof", "wedding"],
    },
    {
        "id": "FAQ-FAM-05",
        "category": "Family Law",
        "question": "Can family disputes be resolved through Mediation instead of lengthy trials?",
        "answer": (
            "Yes. Family courts strongly encourage mediation and counselling for marital, "
            "custody, maintenance, and inheritance disputes. Mediation is confidential, faster, "
            "cost-effective, and lets families craft flexible, mutually acceptable agreements "
            "enforceable as court decrees."
        ),
        "key_principles": ["Confidentiality in Mediation", "Collaborative Settlement", "Enforceable Consent Decree"],
        "action_steps": [
            "Request referral to a court-annexed or certified family mediator.",
            "List non-negotiable priorities and areas open to compromise ahead of sessions.",
            "Have a lawyer review the final Memorandum of Understanding before signing.",
        ],
        "keywords": ["mediation", "family dispute", "settlement", "counselling", "compromise"],
    },
]


AWARENESS_ARTICLES: List[Dict[str, str]] = [
    {
        "title": "Golden Hour Action Plan for Cyber Financial Fraud",
        "category": "Cybercrime and Cybersecurity Law",
        "badge": "Urgent Digital Safety",
        "summary": (
            "Reporting unauthorized UPI, card, or net-banking transfers within the first 1-2 hours "
            "maximizes the chance of placing a lien on recipient accounts before funds are siphoned off."
        ),
        "tips": (
            "1. Call your bank's 24x7 fraud desk immediately to freeze the account/card.\n"
            "2. Dial national cybercrime helpline (e.g., 1930 in India) or submit an online cyber complaint.\n"
            "3. Never share OTPs, screen-sharing access, or PINs with 'customer care' callers."
        ),
    },
    {
        "title": "Know Your Rights During Police Questioning or Arrest",
        "category": "Criminal Law",
        "badge": "Citizen Safeguard",
        "summary": (
            "Constitutional and criminal procedure safeguards protect every citizen from arbitrary "
            "detention, coerced confessions, and denial of legal counsel."
        ),
        "tips": (
            "1. You have the right to know the grounds of arrest and inform a trusted contact.\n"
            "2. You have the right to consult a lawyer (and free legal aid if eligible).\n"
            "3. Custodial production before a Magistrate within statutory time limits is mandatory."
        ),
    },
    {
        "title": "Smart Consumer Checklist Before Online & Retail Purchases",
        "category": "Consumer Protection",
        "badge": "Consumer Empowerment",
        "summary": (
            "Understanding invoice rights, deceptive checkout 'dark patterns', and grievance "
            "escalation helps consumers recover refunds quickly without unnecessary conflict."
        ),
        "tips": (
            "1. Always insist on a proper tax invoice and retain warranty terms.\n"
            "2. Record unboxing videos for high-value online deliveries.\n"
            "3. Escalate unresolved complaints to the Grievance Officer and Consumer Helpline."
        ),
    },
    {
        "title": "Workplace Dignity, Wage Security & Safe Environments",
        "category": "Women's Rights & Labour Law",
        "badge": "Workplace Rights",
        "summary": (
            "Both labour laws and women's protection statutes guarantee timely wages, fair notice, "
            "maternity protection, and harassment-free workplaces."
        ),
        "tips": (
            "1. Keep copies of appointment letters, payslips, and HR communications.\n"
            "2. Workplace harassment complaints can be filed with the Internal/Local Complaints Committee.\n"
            "3. Unpaid wage and wrongful dismissal claims can be brought before Labour Commissioners."
        ),
    },
]


# Atomic Fact Definitions for the Forward Chaining Inference Engine
FACT_LEXICON: Dict[str, Dict] = {
    # Cybercrime facts
    "online_financial_scam": {
        "label": "User reports an online financial scam",
        "category": "Cybercrime and Cybersecurity Law",
        "triggers": [
            "online scam", "financial scam", "upi scam", "phishing link", "fake payment",
            "kyc scam", "lottery scam", "investment scam", "scammed online", "fraudulent link",
            "otp scam", "cyber fraud", "online fraud", "scam",
        ],
    },
    "unauthorized_money_transfer": {
        "label": "Money was transferred or debited without authorization",
        "category": "Cybercrime and Cybersecurity Law",
        "triggers": [
            "without authorization", "unauthorized transfer", "money transferred", "money deducted",
            "debited without", "stolen money", "account hacked", "unauthorised", "money lost",
            "transferred without my consent", "drained my account", "fraudulent transaction",
        ],
    },
    "digital_identity_impersonation": {
        "label": "Fake profile, impersonation, or hacked social account reported",
        "category": "Cybercrime and Cybersecurity Law",
        "triggers": [
            "fake profile", "impersonat", "hacked my account", "identity theft", "fake account",
            "stolen photo", "misusing my name", "social media hack",
        ],
    },
    "online_harassment_or_blackmail": {
        "label": "Online harassment, cyberstalking, or digital extortion reported",
        "category": "Cybercrime and Cybersecurity Law",
        "triggers": [
            "cyberbully", "online harassment", "cyberstalking", "blackmail", "extortion",
            "sextortion", "threatening messages", "leaked photo", "private images",
        ],
    },
    "urgent_incident": {
        "label": "Incident is recent or requires urgent asset freeze",
        "category": "Cybercrime and Cybersecurity Law",
        "triggers": [
            "just happened", "today", "minutes ago", "hours ago", "urgent", "immediately",
            "bank account", "upi", "credit card", "debit card", "net banking",
        ],
    },

    # Criminal Law facts
    "cognizable_offence_reported": {
        "label": "Serious/cognizable crime reported by victim or witness",
        "category": "Criminal Law",
        "triggers": [
            "theft", "robbery", "assault", "attacked", "murder", "kidnap", "cheat",
            "threatened", "physical violence", "stolen", "crime", "offence",
        ],
    },
    "police_refused_fir": {
        "label": "Police refused or delayed registering an FIR",
        "category": "Criminal Law",
        "triggers": [
            "refused fir", "refuse to file fir", "not registering fir", "police refused",
            "won't file fir", "denied fir", "fir not registered",
        ],
    },
    "person_arrested_or_detained": {
        "label": "Person has been arrested or detained by police",
        "category": "Criminal Law",
        "triggers": [
            "arrested", "detained", "in custody", "police station lockup", "taken by police",
            "handcuffed", "custody",
        ],
    },
    "bail_needed": {
        "label": "Bail or protection from arrest is sought",
        "category": "Criminal Law",
        "triggers": ["bail", "anticipatory bail", "jail", "release from custody", "bailable"],
    },

    # Consumer Protection facts
    "product_or_service_issue": {
        "label": "Purchased product is defective or service is deficient",
        "category": "Consumer Protection",
        "triggers": [
            "defective", "damaged product", "faulty", "broken", "fake product",
            "wrong item", "poor service", "non-delivery", "not delivered", "warranty",
            "ecommerce", "online shopping", "hidden charge",
        ],
    },
    "seller_refused_redress": {
        "label": "Seller/company refused refund, replacement, or resolution",
        "category": "Consumer Protection",
        "triggers": [
            "refused refund", "no refund", "won't replace", "denied warranty", "ignored complaint",
            "refusing to return", "customer care refused", "refund denied", "not refunding",
        ],
    },

    # Women's Rights facts
    "workplace_sexual_harassment": {
        "label": "Unwelcome sexual conduct or harassment at workplace reported",
        "category": "Women's Rights",
        "triggers": [
            "workplace harassment", "sexual harassment", "boss harassing", "colleague harassing",
            "posh", "unwanted advances", "hostile workplace", "icc",
        ],
    },
    "domestic_abuse_reported": {
        "label": "Domestic physical, emotional, or economic abuse reported",
        "category": "Women's Rights",
        "triggers": [
            "domestic violence", "husband beats", "in-laws harassing", "dowry", "abusive spouse",
            "thrown out of house", "domestic abuse", "emotional abuse", "economic abuse",
        ],
    },
    "maternity_denial_or_dismissal": {
        "label": "Maternity leave denied or pregnant employee terminated",
        "category": "Women's Rights",
        "triggers": [
            "maternity leave", "pregnant", "fired during pregnancy", "denied maternity",
            "maternity benefit",
        ],
    },

    # Labour Law facts
    "employer_employee_relationship": {
        "label": "Dispute arises within an employment relationship",
        "category": "Labour Law",
        "triggers": [
            "employer", "company", "boss", "hr", "job", "workplace", "employee", "office",
            "salary", "wages", "resigned", "terminated", "fired",
        ],
    },
    "unpaid_wages_or_settlement": {
        "label": "Earned salary, overtime, or final settlement is withheld",
        "category": "Labour Law",
        "triggers": [
            "unpaid salary", "salary not paid", "withheld salary", "withheld my", "salary withheld",
            "pending salary", "final settlement", "overtime not paid", "wages withheld",
            "dues not cleared", "not paying salary", "withholding salary",
        ],
    },
    "wrongful_termination_claim": {
        "label": "Termination without notice, inquiry, or valid cause",
        "category": "Labour Law",
        "triggers": [
            "wrongful termination", "fired without notice", "fired me without", "without notice",
            "terminated suddenly", "terminated without", "fired suddenly", "no notice period",
            "unfairly dismissed", "dismissed without", "laid off without", "sacked without",
        ],
    },
    "workplace_injury_occurred": {
        "label": "Physical injury or accident occurred during work duties",
        "category": "Labour Law",
        "triggers": [
            "injured at work", "workplace accident", "factory injury", "work injury",
            "hurt while working",
        ],
    },

    # Property Law facts
    "tenancy_relationship": {
        "label": "Dispute involves a landlord-tenant rental arrangement",
        "category": "Property Law",
        "triggers": [
            "landlord", "tenant", "rent", "lease", "rental", "flat", "apartment", "house owner",
        ],
    },
    "illegal_eviction_or_lockout": {
        "label": "Landlord threatens forced eviction, lockout, or utility cutoff",
        "category": "Property Law",
        "triggers": [
            "evict", "eviction", "locked out", "cut electricity", "cut water", "throw out",
            "without notice", "forcing me to leave",
        ],
    },
    "deposit_withheld": {
        "label": "Security deposit withheld without valid damage proof",
        "category": "Property Law",
        "triggers": [
            "security deposit", "deposit not returned", "withholding deposit", "refusing deposit",
        ],
    },
    "land_encroachment_or_title": {
        "label": "Boundary encroachment, illegal construction, or title dispute",
        "category": "Property Law",
        "triggers": [
            "encroachment", "boundary", "neighbour built", "land grab", "title deed",
            "sale deed", "property dispute", "trespass",
        ],
    },

    # Family Law facts
    "marital_dispute_or_divorce": {
        "label": "Spouses seeking separation, divorce, or alimony guidance",
        "category": "Family Law",
        "triggers": [
            "divorce", "separation", "alimony", "maintenance", "spouse", "marriage",
            "mutual consent", "husband", "wife",
        ],
    },
    "child_custody_concern": {
        "label": "Dispute involves child custody, visitation, or child support",
        "category": "Family Law",
        "triggers": [
            "child custody", "custody of child", "visitation", "child support", "kid custody",
            "children custody",
        ],
    },

    # Constitutional Law facts
    "state_authority_action": {
        "label": "Action or restriction involves a government/public authority",
        "category": "Constitutional Law",
        "triggers": [
            "government", "public authority", "state", "municipality", "official",
            "ministry", "constitution", "fundamental right", "freedom of speech", "privacy",
            "discrimination", "writ", "public interest",
        ],
    },
    "fundamental_right_infringed": {
        "label": "Alleged violation of equality, speech, privacy, or liberty",
        "category": "Constitutional Law",
        "triggers": [
            "fundamental right", "violated my right", "censored", "discriminated",
            "right to privacy", "freedom of speech", "equality", "unlawful restriction",
            "arbitrary order",
        ],
    },
}


@dataclass(frozen=True)
class InferenceRule:
    """Represents an IF-THEN rule in the Forward Chaining Knowledge Base."""

    id: str
    name: str
    category: str
    conditions_all: List[str]          # All facts must be present in Working Memory (AND)
    conditions_any: List[str] = field(default_factory=list)  # At least one must be present if non-empty (OR)
    derived_facts: List[str] = field(default_factory=list)   # Facts added to Working Memory when fired
    conclusion: str = ""
    legal_basis: str = ""
    guidance: List[str] = field(default_factory=list)
    priority: int = 10                 # Higher priority fires earlier when multiple rules match
    is_terminal: bool = True           # Whether this rule yields an end-user legal advisory conclusion
    related_faq_ids: List[str] = field(default_factory=list)

    def format_if_then(self) -> str:
        """Human-readable IF ... AND ... THEN ... representation."""
        clauses = [
            FACT_LEXICON.get(c, {}).get("label", c.replace("_", " "))
            for c in self.conditions_all
        ]
        if self.conditions_any:
            any_text = " OR ".join(
                FACT_LEXICON.get(c, {}).get("label", c.replace("_", " "))
                for c in self.conditions_any
            )
            clauses.append(f"({any_text})")
        if_part = " AND ".join(clauses)
        then_part = self.conclusion or (
            "Derive " + ", ".join(self.derived_facts)
        )
        return f"IF {if_part} THEN {then_part}"


RULES: List[InferenceRule] = [
    # --- CYBERCRIME MULTI-HOP CHAIN ---
    InferenceRule(
        id="R-CYB-01",
        name="Online Financial Fraud Classification",
        category="Cybercrime and Cybersecurity Law",
        conditions_all=["online_financial_scam", "unauthorized_money_transfer"],
        derived_facts=["possible_cyber_financial_fraud", "digital_evidence_preservation_needed"],
        conclusion=(
            "Classify the issue as a possible cyber financial fraud and initiate immediate "
            "fraud-reporting and account-protection guidance."
        ),
        legal_basis=(
            "Cybercrime & Information Technology frameworks (unauthorized electronic fund "
            "transfer, cheating by personation, and bank zero/limited-liability guidelines)."
        ),
        guidance=[
            "Immediately contact your bank's 24x7 fraud helpline to block cards, UPI, and net-banking.",
            "Report the incident on the national cybercrime helpline/portal (e.g., 1930 / cybercrime portal) with transaction IDs and timestamps.",
            "Do not delete SMS alerts, phishing links, call logs, or payment screenshots.",
        ],
        priority=100,
        is_terminal=True,
        related_faq_ids=["FAQ-CYB-01", "FAQ-CYB-04"],
    ),
    InferenceRule(
        id="R-CYB-02",
        name="Golden-Hour Bank Lien & Freeze Escalation",
        category="Cybercrime and Cybersecurity Law",
        conditions_all=["possible_cyber_financial_fraud", "urgent_incident"],
        derived_facts=["golden_hour_freeze_protocol"],
        conclusion=(
            "Trigger Golden-Hour Freeze Protocol: prioritize bank lien marking and cyber cell "
            "acknowledgment number within the first 1-2 hours."
        ),
        legal_basis="Payment regulator emergency fraud-mitigation & bank dispute timelines.",
        guidance=[
            "Obtain a written/SMS fraud complaint reference number from both your bank and cyber portal.",
            "Request formal chargeback or beneficiary-account lien freezing immediately.",
        ],
        priority=90,
        is_terminal=True,
        related_faq_ids=["FAQ-CYB-01"],
    ),
    InferenceRule(
        id="R-CYB-03",
        name="Digital Identity Theft & Impersonation Advisory",
        category="Cybercrime and Cybersecurity Law",
        conditions_all=["digital_identity_impersonation"],
        derived_facts=["cyber_impersonation_offence", "digital_evidence_preservation_needed"],
        conclusion=(
            "Classify as potential digital identity theft / cheating by personation and advise "
            "platform takedown plus cybercrime reporting."
        ),
        legal_basis="Identity theft & impersonation provisions under cybercrime laws.",
        guidance=[
            "Capture full-screen screenshots showing the fake profile URL and impersonating posts.",
            "Submit an official impersonation report to the social platform's Grievance Officer.",
            "Alert your contacts and file a cybercrime report if financial solicitation is involved.",
        ],
        priority=85,
        is_terminal=True,
        related_faq_ids=["FAQ-CYB-02", "FAQ-CYB-04"],
    ),
    InferenceRule(
        id="R-CYB-04",
        name="Cyberbullying & Online Extortion Protection",
        category="Cybercrime and Cybersecurity Law",
        conditions_all=["online_harassment_or_blackmail"],
        derived_facts=["online_harassment_offence", "digital_evidence_preservation_needed"],
        conclusion=(
            "Classify as online harassment / cyber extortion and recommend immediate evidence "
            "preservation, non-payment, and cyber police intervention."
        ),
        legal_basis="Anti-cyberstalking, criminal intimidation, and privacy protection laws.",
        guidance=[
            "Do not yield to blackmail or pay extortion demands.",
            "Preserve original chat threads, URLs, and caller IDs without editing.",
            "File an urgent complaint with local cyber police and request platform content removal.",
        ],
        priority=88,
        is_terminal=True,
        related_faq_ids=["FAQ-CYB-03", "FAQ-CYB-04"],
    ),
    InferenceRule(
        id="R-CYB-05",
        name="General Online Scam Advisory",
        category="Cybercrime and Cybersecurity Law",
        conditions_all=["online_financial_scam"],
        derived_facts=["digital_evidence_preservation_needed"],
        conclusion=(
            "Identify suspicious online financial scam activity and recommend preventive account "
            "securing and cyber reporting."
        ),
        legal_basis="Cyber fraud prevention and electronic communication safeguards.",
        guidance=[
            "Never share OTPs, PINs, or remote screen-sharing permissions.",
            "Change banking passwords and report phishing domains/numbers to cyber authorities.",
        ],
        priority=55,
        is_terminal=True,
        related_faq_ids=["FAQ-CYB-01", "FAQ-CYB-05"],
    ),
    InferenceRule(
        id="R-CYB-06",
        name="Digital Evidence Chain-of-Custody Chain",
        category="Cybercrime and Cybersecurity Law",
        conditions_all=["digital_evidence_preservation_needed"],
        derived_facts=["evidence_chain_advised"],
        conclusion=(
            "Apply Digital Evidence Integrity Rule: preserve original devices, headers, and "
            "unaltered transaction logs for legal admissibility."
        ),
        legal_basis="Electronic evidence admissibility and chain-of-custody standards.",
        guidance=[
            "Keep original devices intact and export unedited transaction/email metadata.",
            "Maintain a chronological incident log with exact dates, times, and amounts.",
        ],
        priority=40,
        is_terminal=True,
        related_faq_ids=["FAQ-CYB-04"],
    ),

    # --- CRIMINAL LAW CHAIN ---
    InferenceRule(
        id="R-CRM-01",
        name="Police Refusal of FIR Escalation",
        category="Criminal Law",
        conditions_all=["cognizable_offence_reported", "police_refused_fir"],
        derived_facts=["fir_escalation_required"],
        conclusion=(
            "Classify as unlawful non-registration of a cognizable offence and provide formal "
            "escalation steps to senior police and the Magistrate."
        ),
        legal_basis="Criminal Procedure rules mandating FIR registration for cognizable offences.",
        guidance=[
            "Send your written, signed complaint by registered post/email to the Superintendent of Police.",
            "Attach copies of medical, photo, or witness evidence.",
            "If still unregistered, consult an advocate to petition the Judicial Magistrate for registration direction.",
        ],
        priority=95,
        is_terminal=True,
        related_faq_ids=["FAQ-CRM-01"],
    ),
    InferenceRule(
        id="R-CRM-02",
        name="Arrested Person Safeguards",
        category="Criminal Law",
        conditions_all=["person_arrested_or_detained"],
        derived_facts=["custodial_rights_triggered", "legal_representation_needed"],
        conclusion=(
            "Activate Custodial Rights Advisory: right to grounds of arrest, legal counsel, "
            "family notification, and Magistrate production."
        ),
        legal_basis="Constitutional & Criminal Procedure protections against arbitrary detention.",
        guidance=[
            "Insist on being informed of the exact grounds of arrest and notifying a relative.",
            "Exercise the right to consult a lawyer (or free legal aid) before interrogation.",
            "Ensure medical examination and Magistrate production within statutory time limits.",
        ],
        priority=92,
        is_terminal=True,
        related_faq_ids=["FAQ-CRM-02", "FAQ-CRM-03"],
    ),
    InferenceRule(
        id="R-CRM-03",
        name="Bail & Custody Chained Advisory",
        category="Criminal Law",
        conditions_all=["bail_needed"],
        conditions_any=["person_arrested_or_detained", "cognizable_offence_reported"],
        derived_facts=["bail_strategy_required"],
        conclusion=(
            "Determine bail pathway (Bailable vs Non-Bailable / Anticipatory Bail) based on "
            "the statutory sections invoked."
        ),
        legal_basis="Bail jurisprudence balancing personal liberty and investigation integrity.",
        guidance=[
            "Obtain a copy of the FIR to check whether the alleged sections are bailable or non-bailable.",
            "Engage a criminal advocate to file for regular or anticipatory bail with surety documents.",
        ],
        priority=80,
        is_terminal=True,
        related_faq_ids=["FAQ-CRM-03"],
    ),
    InferenceRule(
        id="R-CRM-04",
        name="Cognizable Offence Initial Reporting",
        category="Criminal Law",
        conditions_all=["cognizable_offence_reported"],
        derived_facts=["criminal_complaint_advised"],
        conclusion=(
            "Advise prompt filing of a formal written police complaint / FIR and preservation "
            "of physical or medical evidence."
        ),
        legal_basis="Criminal investigation initiation procedures.",
        guidance=[
            "Report the incident promptly at the nearest police station (Zero FIR applies if outside local jurisdiction).",
            "Obtain a free copy or acknowledgment receipt of the filed FIR.",
        ],
        priority=50,
        is_terminal=True,
        related_faq_ids=["FAQ-CRM-01", "FAQ-CRM-04"],
    ),

    # --- CONSUMER PROTECTION CHAIN ---
    InferenceRule(
        id="R-CON-01",
        name="Consumer Redressal & Unfair Practice Escalation",
        category="Consumer Protection",
        conditions_all=["product_or_service_issue", "seller_refused_redress"],
        derived_facts=["consumer_commission_eligible"],
        conclusion=(
            "Classify as a consumer dispute involving defective goods/service deficiency and "
            "unfair refusal of redressal; recommend formal consumer commission escalation."
        ),
        legal_basis="Consumer Protection statutory right to redressal, refund, and compensation.",
        guidance=[
            "Preserve tax invoice, warranty terms, defect photos, and written refusal emails.",
            "Issue a written notice giving 7-15 days for refund or replacement.",
            "File a complaint on the National Consumer Helpline or online Consumer Commission portal.",
        ],
        priority=92,
        is_terminal=True,
        related_faq_ids=["FAQ-CON-06", "FAQ-CON-07", "FAQ-CON-10"],
    ),
    InferenceRule(
        id="R-CON-02",
        name="Consumer Defect / Service Grievance Initiation",
        category="Consumer Protection",
        conditions_all=["product_or_service_issue"],
        derived_facts=["formal_consumer_notice_advised"],
        conclusion=(
            "Identify a potential consumer product defect or service deficiency and guide initial "
            "written grievance documentation."
        ),
        legal_basis="Consumer rights to quality, transparent pricing, and grievance redressal.",
        guidance=[
            "Document the defect or service lapse with dated invoices and screenshots.",
            "Submit a written complaint to the seller's or marketplace's Grievance Officer.",
        ],
        priority=55,
        is_terminal=True,
        related_faq_ids=["FAQ-CON-06", "FAQ-CON-08", "FAQ-CON-09"],
    ),

    # --- WOMEN'S RIGHTS CHAIN ---
    InferenceRule(
        id="R-WOM-01",
        name="Workplace Sexual Harassment (POSH) Redressal",
        category="Women's Rights",
        conditions_all=["workplace_sexual_harassment"],
        derived_facts=["icc_complaint_eligible", "anti_retaliation_protection"],
        conclusion=(
            "Classify as workplace sexual harassment and activate Internal/Local Complaints "
            "Committee (ICC/LC) inquiry and anti-retaliation guidance."
        ),
        legal_basis="Prevention of Workplace Sexual Harassment statutes and safe-workplace mandates.",
        guidance=[
            "Preserve emails, messages, dates, and witness details in a secure personal backup.",
            "Submit a written complaint to the organization's ICC (or district Local Committee if <10 staff or against employer).",
            "Request interim workplace protection (reassignment/leave) during confidential inquiry.",
        ],
        priority=96,
        is_terminal=True,
        related_faq_ids=["FAQ-WOM-01", "FAQ-WOM-05"],
    ),
    InferenceRule(
        id="R-WOM-02",
        name="Domestic Violence Protection & Residence Relief",
        category="Women's Rights",
        conditions_all=["domestic_abuse_reported"],
        derived_facts=["protection_order_eligible", "free_legal_aid_eligible"],
        conclusion=(
            "Classify as domestic violence (physical, emotional, or economic) and advise "
            "immediate safety, Protection Officer contact, and residence/protection orders."
        ),
        legal_basis="Domestic Violence Protection statutes (protection, residence & monetary relief).",
        guidance=[
            "If in immediate danger, contact emergency services or women's helplines (e.g., 181 / 112).",
            "Consult a Protection Officer or One Stop Centre to file a Domestic Incident Report.",
            "Seek court protection, shared-household residence, and interim maintenance orders.",
        ],
        priority=98,
        is_terminal=True,
        related_faq_ids=["FAQ-WOM-02", "FAQ-WOM-05"],
    ),
    InferenceRule(
        id="R-WOM-03",
        name="Maternity Job Protection Advisory",
        category="Women's Rights",
        conditions_all=["maternity_denial_or_dismissal"],
        derived_facts=["maternity_statutory_breach", "labour_commissioner_eligible"],
        conclusion=(
            "Identify potential violation of maternity benefit and job-security protections; "
            "advise statutory complaint before Labour authorities."
        ),
        legal_basis="Maternity Benefit statutes prohibiting dismissal during pregnancy/maternity leave.",
        guidance=[
            "Preserve written leave requests, medical certificates, and HR/termination emails.",
            "Serve a written notice citing statutory maternity protections and seek Labour Commissioner help.",
        ],
        priority=90,
        is_terminal=True,
        related_faq_ids=["FAQ-WOM-03"],
    ),
    InferenceRule(
        id="R-WOM-04",
        name="Free Legal Aid Eligibility Chain",
        category="Women's Rights",
        conditions_all=["free_legal_aid_eligible"],
        derived_facts=["dlsa_referral_advised"],
        conclusion=(
            "Apply Free Legal Aid Rule: women facing abuse or hardship are eligible for free "
            "counsel through District Legal Services Authorities."
        ),
        legal_basis="Legal Services Authorities statutory entitlement to free legal aid.",
        guidance=[
            "Approach the nearest District Legal Services Authority (DLSA) or legal aid clinic for free representation.",
        ],
        priority=45,
        is_terminal=True,
        related_faq_ids=["FAQ-WOM-05"],
    ),

    # --- LABOUR LAW CHAIN ---
    InferenceRule(
        id="R-LAB-01",
        name="Unpaid Wages & Final Settlement Recovery",
        category="Labour Law",
        conditions_all=["unpaid_wages_or_settlement"],
        conditions_any=["employer_employee_relationship", "unpaid_wages_or_settlement"],
        derived_facts=["wage_recovery_claim_eligible", "labour_commissioner_eligible"],
        conclusion=(
            "Classify as an unpaid wage / settlement dispute and recommend formal written "
            "demand followed by Labour Commissioner claim."
        ),
        legal_basis="Payment of Wages & Labour Code protections against arbitrary wage withholding.",
        guidance=[
            "Compile offer letter, payslips, bank statements, and attendance/exit emails.",
            "Send a formal written demand notice specifying the exact unpaid amount and deadline.",
            "File a recovery complaint with the regional Labour Commissioner if unpaid.",
        ],
        priority=88,
        is_terminal=True,
        related_faq_ids=["FAQ-LAB-01"],
    ),
    InferenceRule(
        id="R-LAB-02",
        name="Wrongful Termination Due-Process Check",
        category="Labour Law",
        conditions_all=["wrongful_termination_claim"],
        derived_facts=["termination_challenge_eligible", "labour_commissioner_eligible"],
        conclusion=(
            "Classify as potential wrongful termination lacking due notice or inquiry; advise "
            "contract review and labour dispute filing."
        ),
        legal_basis="Industrial/Employment termination rules, notice pay & natural justice.",
        guidance=[
            "Demand written termination reasons and check contractual notice/severance terms.",
            "Challenge arbitrary dismissal before the Labour Commissioner or civil/labour court.",
        ],
        priority=86,
        is_terminal=True,
        related_faq_ids=["FAQ-LAB-02", "FAQ-LAB-03"],
    ),
    InferenceRule(
        id="R-LAB-03",
        name="Workplace Injury Compensation Chain",
        category="Labour Law",
        conditions_all=["workplace_injury_occurred"],
        derived_facts=["employee_compensation_eligible"],
        conclusion=(
            "Classify as a work-related injury eligible for employer-funded medical care and "
            "statutory compensation."
        ),
        legal_basis="Employees' Compensation & Occupational Safety statutes.",
        guidance=[
            "Ensure immediate hospital records link the injury to workplace duties.",
            "Report the accident formally to management and file an employee insurance/compensation claim.",
        ],
        priority=85,
        is_terminal=True,
        related_faq_ids=["FAQ-LAB-04"],
    ),

    # --- PROPERTY LAW CHAIN ---
    InferenceRule(
        id="R-PRP-01",
        name="Illegal Eviction & Utility Cutoff Protection",
        category="Property Law",
        conditions_all=["tenancy_relationship", "illegal_eviction_or_lockout"],
        derived_facts=["unlawful_eviction_remedy"],
        conclusion=(
            "Classify as unlawful eviction / interference with essential utilities and advise "
            "injunction relief through Rent Authority or civil court."
        ),
        legal_basis="Tenancy & Rent Control due-process rules prohibiting forcible eviction.",
        guidance=[
            "Keep your lease agreement, rent receipts, and proof of utility disconnection.",
            "Do not vacate under illegal coercion; seek police assistance if threatened with force.",
            "File for an urgent injunction before the Rent Authority or civil court.",
        ],
        priority=93,
        is_terminal=True,
        related_faq_ids=["FAQ-PRP-01"],
    ),
    InferenceRule(
        id="R-PRP-02",
        name="Security Deposit Recovery Advisory",
        category="Property Law",
        conditions_all=["tenancy_relationship", "deposit_withheld"],
        derived_facts=["deposit_recovery_notice_eligible"],
        conclusion=(
            "Classify as unjustified withholding of tenancy security deposit and recommend "
            "itemized accounting demand and recovery action."
        ),
        legal_basis="Tenancy contract law & normal wear-and-tear principles.",
        guidance=[
            "Share move-in/move-out condition photos and demand itemized deduction receipts.",
            "Serve a legal notice for refund prior to filing before the Rent Authority or civil court.",
        ],
        priority=84,
        is_terminal=True,
        related_faq_ids=["FAQ-PRP-02"],
    ),
    InferenceRule(
        id="R-PRP-03",
        name="Encroachment & Title Verification Advisory",
        category="Property Law",
        conditions_all=["land_encroachment_or_title"],
        derived_facts=["title_demarcation_required"],
        conclusion=(
            "Classify as a property title or boundary encroachment dispute and recommend "
            "official survey demarcation and preventive civil injunction."
        ),
        legal_basis="Property Transfer, Registration & Specific Relief (Injunction) principles.",
        guidance=[
            "Verify registered Sale Deed, 30-year encumbrance records, and revenue survey maps.",
            "Apply for official boundary demarcation and seek a civil injunction against ongoing encroachment.",
        ],
        priority=80,
        is_terminal=True,
        related_faq_ids=["FAQ-PRP-03", "FAQ-PRP-04"],
    ),

    # --- FAMILY LAW CHAIN ---
    InferenceRule(
        id="R-FAM-01",
        name="Child Custody Welfare Priority Rule",
        category="Family Law",
        conditions_all=["child_custody_concern"],
        derived_facts=["child_best_interest_standard", "family_mediation_recommended"],
        conclusion=(
            "Apply 'Best Interests of the Child' standard for custody/visitation and recommend "
            "family court parenting-plan mediation."
        ),
        legal_basis="Guardianship & Family Law child-welfare doctrine.",
        guidance=[
            "Prioritize schooling, health, and emotional stability; avoid involving children in disputes.",
            "Document caregiving history and propose a clear visitation/co-parenting schedule.",
        ],
        priority=89,
        is_terminal=True,
        related_faq_ids=["FAQ-FAM-02", "FAQ-FAM-05"],
    ),
    InferenceRule(
        id="R-FAM-02",
        name="Divorce, Alimony & Separation Advisory",
        category="Family Law",
        conditions_all=["marital_dispute_or_divorce"],
        derived_facts=["family_mediation_recommended"],
        conclusion=(
            "Identify marital separation / maintenance issue and outline mutual vs contested "
            "family court remedies and interim support."
        ),
        legal_basis="Marriage, Divorce & Spousal Maintenance statutes.",
        guidance=[
            "Compile marriage proof, income/expense disclosures, and shared asset records.",
            "Explore court-annexed mediation for mutual settlement before prolonged litigation.",
        ],
        priority=78,
        is_terminal=True,
        related_faq_ids=["FAQ-FAM-01", "FAQ-FAM-03", "FAQ-FAM-05"],
    ),
    InferenceRule(
        id="R-FAM-03",
        name="Family Mediation Pathway Chain",
        category="Family Law",
        conditions_all=["family_mediation_recommended"],
        derived_facts=["mediation_pathway_activated"],
        conclusion=(
            "Recommend Family Court Mediation to achieve faster, confidential, and mutually "
            "enforceable consent terms."
        ),
        legal_basis="Alternative Dispute Resolution (ADR) & Family Courts Act mediation mandate.",
        guidance=[
            "Prepare clear settlement priorities and have an advocate review any final agreement.",
        ],
        priority=42,
        is_terminal=True,
        related_faq_ids=["FAQ-FAM-05"],
    ),

    # --- CONSTITUTIONAL LAW CHAIN ---
    InferenceRule(
        id="R-CON-01",
        name="Fundamental Rights Infringement & Writ Remedy",
        category="Constitutional Law",
        conditions_all=["state_authority_action", "fundamental_right_infringed"],
        derived_facts=["constitutional_writ_eligible"],
        conclusion=(
            "Classify as a potential Fundamental Rights violation by a public authority and "
            "advise constitutional writ / judicial review remedies."
        ),
        legal_basis="Constitutional Fundamental Rights & High/Supreme Court Writ Jurisdiction.",
        guidance=[
            "Preserve the impugned government notice, order, or policy in full.",
            "Seek written reasons from the authority and evaluate administrative appeals.",
            "Consult a constitutional advocate regarding filing a Writ Petition (Mandamus/Certiorari/Habeas Corpus).",
        ],
        priority=94,
        is_terminal=True,
        related_faq_ids=["FAQ-CON-01", "FAQ-CON-02", "FAQ-CON-03", "FAQ-CON-04"],
    ),
    InferenceRule(
        id="R-CON-02",
        name="Constitutional Rights Information Advisory",
        category="Constitutional Law",
        conditions_any=["fundamental_right_infringed", "state_authority_action"],
        conditions_all=[],
        derived_facts=["constitutional_review_noted"],
        conclusion=(
            "Evaluate whether state action or reasonable restrictions apply under constitutional "
            "equality, speech, and privacy principles."
        ),
        legal_basis="Constitutional Principles of Equality, Liberty & Proportionality.",
        guidance=[
            "Verify whether the restriction comes from a public authority backed by valid law.",
            "Consult constitutional FAQs or a public-law practitioner for specific remedies.",
        ],
        priority=48,
        is_terminal=True,
        related_faq_ids=["FAQ-CON-01", "FAQ-CON-03", "FAQ-CON-04"],
    ),
]


def get_faqs_dataframe() -> pd.DataFrame:
    """Return all FAQs as a structured Pandas DataFrame."""
    df = pd.DataFrame(FAQS)
    df["keywords_str"] = df["keywords"].apply(lambda k: ", ".join(k))
    df["principles_str"] = df["key_principles"].apply(lambda p: " | ".join(p))
    return df


def get_rules_dataframe() -> pd.DataFrame:
    """Return all IF-THEN production rules as a Pandas DataFrame."""
    rows = []
    for r in RULES:
        rows.append(
            {
                "Rule ID": r.id,
                "Rule Name": r.name,
                "Category": r.category,
                "IF Conditions (ALL)": ", ".join(r.conditions_all) if r.conditions_all else "—",
                "IF Conditions (ANY)": ", ".join(r.conditions_any) if r.conditions_any else "—",
                "THEN Derived Facts": ", ".join(r.derived_facts),
                "Priority": r.priority,
                "Statement": r.format_if_then(),
            }
        )
    return pd.DataFrame(rows)
