# Legal FAQ Advisory System Using Forward Chaining Inference Engine

An interactive, AI-powered **Rule-Based Legal FAQ Advisory System** built with **Python**, **Streamlit**, **Pandas**, and a genuine multi-cycle **Forward Chaining Inference Engine**.

> **Important Disclaimer:** This application provides general legal information for **educational and academic demonstration purposes only**. It does not constitute legal advice and does not replace consultation with a qualified lawyer.

---

## Features

- **Home Dashboard:** Project overview, live knowledge-base metrics, clickable legal category cards, quick scenario launchers, and FAQ spotlight.
- **8 Legal FAQ Categories (40 Curated FAQs):**
  1. Constitutional Law
  2. Criminal Law
  3. Cybercrime and Cybersecurity Law
  4. Consumer Protection
  5. Women's Rights
  6. Labour Law
  7. Property Law
  8. Family Law
- **AI Legal Assistant:**
  - Free-text question input + sample legal scenarios + optional manual fact selector.
  - Automated keyword & atomic fact extraction.
  - Multi-hop Forward Chaining execution with step-by-step trace (`Working Memory` before/after, matched `IF` conditions, fired rule ID, and newly derived facts).
  - Session chat history with one-click **Clear Conversation**.
- **Forward Chaining Engine Explorer:** Interactive fact sandbox and searchable `IF-THEN` rule knowledge base table.
- **Legal Awareness & Checklist:** Preventive legal literacy cards and evidence preservation tips.
- **Feedback, About & Contact:** Persisted user feedback form (`data/feedback.csv`), architecture summary, and legal-aid referral guidance.

---

## Project Structure

```text
legal_faq_advisory_system/
├── app.py                  # Main Streamlit frontend & multi-page dashboard
├── inference_engine.py     # Forward Chaining Inference Engine & NLP fact extractor
├── legal_kb.py             # 8 categories, 40 FAQs, fact lexicon, 24+ IF-THEN rules
├── ui_components.py        # Blue/White/Gold CSS theme, animations & trace renderers
├── requirements.txt        # Python dependencies (streamlit, pandas)
├── assets/                 # Legal-themed background & hero banner visuals
└── tests/
    └── test_engine.py      # Unit tests for Forward Chaining & knowledge base
```

---

## Running Locally

1. **Install dependencies** (if not already installed):
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the unit tests:**
   ```bash
   python -m unittest discover -s tests -v
   ```

3. **Start the Streamlit web application:**
   ```bash
   streamlit run app.py
   ```

Then open the local URL printed by Streamlit (typically `http://localhost:8501`).
