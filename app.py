"""
Legal FAQ Advisory System Using Forward Chaining Inference Engine
Main Streamlit Web Application
"""

from __future__ import annotations

from datetime import datetime
import html
from pathlib import Path
from typing import Dict, List

import pandas as pd
import streamlit as st

from inference_engine import ForwardChainingEngine, InferenceResult
from legal_kb import (
    AWARENESS_ARTICLES,
    CATEGORIES,
    CATEGORY_NAMES,
    FAQS,
    FACT_LEXICON,
    RULES,
    get_faqs_dataframe,
    get_rules_dataframe,
)
from ui_components import (
    inject_custom_css,
    load_image_base64,
    render_disclaimer,
    render_faq_card,
    render_hero_banner,
    render_inference_result,
)

APP_TITLE = "Legal FAQ Advisory System Using Forward Chaining Inference Engine"
DATA_DIR = Path(__file__).resolve().parent / "data"
FEEDBACK_FILE = DATA_DIR / "feedback.csv"

NAV_OPTIONS = [
    "🏠 Home Dashboard",
    "🤖 AI Legal Assistant",
    "📚 Legal FAQ Categories",
    "⚙️ Forward Chaining Engine",
    "🛡️ Legal Awareness",
    "💬 Feedback, About & Contact",
]

SAMPLE_QUESTIONS: List[Dict[str, str]] = [
    {
        "label": "💳 Online Financial Scam & Unauthorized Transfer",
        "query": (
            "I received an online financial scam link and money was transferred "
            "from my bank account via UPI without authorization just minutes ago."
        ),
    },
    {
        "label": "🛒 Defective Product & Refused Refund",
        "query": (
            "I bought an expensive electronic item from an ecommerce store, it arrived "
            "defective, and the seller refused refund and denied warranty."
        ),
    },
    {
        "label": "💼 Unpaid Salary & Wrongful Termination",
        "query": (
            "My employer terminated me suddenly without notice period and has "
            "withheld my unpaid salary and final settlement."
        ),
    },
    {
        "label": "🏠 Landlord Lockout & Withheld Deposit",
        "query": (
            "My landlord cut electricity to force eviction without notice and is "
            "refusing to return my security deposit."
        ),
    },
    {
        "label": "⚖️ Police Refused FIR Registration",
        "query": (
            "My phone and wallet were stolen in a theft incident, and the local police "
            "station refused to register my FIR."
        ),
    },
    {
        "label": "👩🏽‍⚖️ Workplace Harassment Complaint",
        "query": (
            "A senior colleague is engaging in workplace sexual harassment and creating "
            "a hostile environment at the office."
        ),
    },
]


def init_session_state() -> None:
    """Initialize Streamlit session state variables cleanly."""
    if "nav_page" not in st.session_state:
        st.session_state.nav_page = NAV_OPTIONS[0]
    if "selected_faq_category" not in st.session_state:
        st.session_state.selected_faq_category = "All Categories"
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    if "assistant_draft_query" not in st.session_state:
        st.session_state.assistant_draft_query = ""
    if "pending_auto_run" not in st.session_state:
        st.session_state.pending_auto_run = False


def navigate_to(page: str, category: str | None = None, query: str | None = None) -> None:
    """Callback helper to navigate across pages safely before widget rendering."""
    st.session_state.nav_page = page
    if category is not None:
        st.session_state.selected_faq_category = category
    if query is not None:
        st.session_state.assistant_draft_query = query
        st.session_state.pending_auto_run = True


def load_feedback_df() -> pd.DataFrame:
    """Load persisted feedback records using Pandas."""
    if FEEDBACK_FILE.exists():
        try:
            return pd.read_csv(FEEDBACK_FILE)
        except Exception:
            pass
    return pd.DataFrame(
        columns=["Timestamp", "Name", "Role", "Rating", "Helpful_Area", "Comments"]
    )


def save_feedback_entry(
    name: str, role: str, rating: int, helpful_area: str, comments: str
) -> None:
    """Append a feedback entry to data/feedback.csv."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    df = load_feedback_df()
    new_row = pd.DataFrame(
        [
            {
                "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "Name": name.strip() or "Anonymous",
                "Role": role,
                "Rating": rating,
                "Helpful_Area": helpful_area,
                "Comments": comments.strip(),
            }
        ]
    )
    updated = pd.concat([df, new_row], ignore_index=True)
    updated.to_csv(FEEDBACK_FILE, index=False)


def render_sidebar(engine: ForwardChainingEngine) -> str:
    """Render navigation sidebar with legal branding, stats, and disclaimer."""
    with st.sidebar:
        pattern_uri = load_image_base64("legal_pattern_bg.jpg")
        header_style = (
            f"background-image: linear-gradient(135deg, rgba(8,23,46,0.92), rgba(20,54,102,0.88)), url('{pattern_uri}');"
            if pattern_uri
            else "background: rgba(255,255,255,0.06);"
        )
        st.markdown(
            f"""
            <div style="{header_style} background-size:cover; border:1px solid rgba(212,175,55,0.55);
                        border-radius:14px; padding:1rem; margin-bottom:1rem; text-align:center;">
                <div style="font-size:2rem; margin-bottom:0.2rem;">⚖️</div>
                <div style="font-weight:700; font-size:1.02rem; color:#FFFFFF;">
                    Legal FAQ Advisory AI
                </div>
                <div style="font-size:0.76rem; color:#FDE68A; margin-top:0.2rem;">
                    Forward Chaining Inference Engine
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        selected_page = st.radio(
            "Navigation",
            options=NAV_OPTIONS,
            key="nav_page",
            label_visibility="collapsed",
        )

        st.markdown("---")
        c1, c2 = st.columns(2)
        with c1:
            st.metric("Total FAQs", len(FAQS))
        with c2:
            st.metric("IF-THEN Rules", len(RULES))
        st.caption(
            f"📂 {len(CATEGORIES)} Legal Domains  •  🧠 {len(FACT_LEXICON)} Tracked Facts"
        )

        st.markdown("---")
        st.markdown(
            """
            <div style="background:rgba(245,158,11,0.14); border:1px solid rgba(245,158,11,0.55);
                        border-radius:10px; padding:0.7rem; font-size:0.78rem; line-height:1.4;">
                <strong>⚠️ Educational Notice:</strong><br/>
                Provides general legal information only. Does not substitute advice from a qualified lawyer.
            </div>
            """,
            unsafe_allow_html=True,
        )
    return selected_page


def page_home_dashboard() -> None:
    """Render the Home Dashboard page."""
    render_hero_banner(
        title="Legal FAQ Advisory System Using Forward Chaining Inference Engine",
        subtitle=(
            "Welcome to an intelligent rule-based legal advisory dashboard. Ask everyday legal "
            "questions, watch the Forward Chaining AI reason step by step over IF-THEN rules, "
            "and explore curated FAQs across 8 essential areas of law."
        ),
        badge="AI Expert System • Rule-Based Legal Guidance",
    )

    render_disclaimer(compact=False)

    # KPI Row
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Total FAQs Available</div>
                <div class="kpi-value">{len(FAQS)}</div>
                <div class="kpi-sub">Structured Q&As with action steps</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with k2:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Legal Categories</div>
                <div class="kpi-value">{len(CATEGORIES)}</div>
                <div class="kpi-sub">Constitutional to Family Law</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with k3:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">IF-THEN Rules</div>
                <div class="kpi-value">{len(RULES)}</div>
                <div class="kpi-sub">Multi-hop forward chaining rules</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with k4:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Atomic Facts Tracked</div>
                <div class="kpi-value">{len(FACT_LEXICON)}</div>
                <div class="kpi-sub">NLP keyword & fact mapping</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<br/>", unsafe_allow_html=True)

    # Project Overview + Quick Access
    col_ov, col_qa = st.columns([1.35, 1])
    with col_ov:
        st.markdown("<h3 class='section-heading'>Project Overview</h3>", unsafe_allow_html=True)
        st.write(
            "This system demonstrates a transparent **AI Expert System** for general legal literacy. "
            "Unlike opaque black-box chatbots, it extracts structured facts from your question, "
            "populates a **Working Memory**, and executes a **Forward Chaining Inference Engine** "
            "that fires matching IF-THEN rules iteratively until reaching actionable legal guidance."
        )
        b1, b2, b3 = st.columns(3)
        with b1:
            st.button(
                "🤖 Open AI Assistant",
                type="primary",
                width="stretch",
                on_click=navigate_to,
                args=("🤖 AI Legal Assistant",),
            )
        with b2:
            st.button(
                "📚 Search Legal FAQs",
                width="stretch",
                on_click=navigate_to,
                args=("📚 Legal FAQ Categories", "All Categories"),
            )
        with b3:
            st.button(
                "⚙️ Inspect Engine",
                width="stretch",
                on_click=navigate_to,
                args=("⚙️ Forward Chaining Engine",),
            )

    with col_qa:
        st.markdown("<h3 class='section-heading'>Quick Legal Assistance</h3>", unsafe_allow_html=True)
        st.caption("Test a real-world scenario instantly with the Forward Chaining AI:")
        for sample in SAMPLE_QUESTIONS[:3]:
            st.button(
                sample["label"],
                key=f"home_sample_{sample['label']}",
                width="stretch",
                on_click=navigate_to,
                args=("🤖 AI Legal Assistant", None, sample["query"]),
            )

    st.markdown("<br/>", unsafe_allow_html=True)
    st.markdown("<h3 class='section-heading'>Categories of Legal Questions</h3>", unsafe_allow_html=True)

    faq_counts = get_faqs_dataframe()["category"].value_counts().to_dict()
    for row_start in range(0, len(CATEGORIES), 4):
        cols = st.columns(4)
        for col, cat in zip(cols, CATEGORIES[row_start : row_start + 4]):
            with col:
                count = faq_counts.get(cat["name"], 0)
                st.markdown(
                    f"""
                    <div class="cat-card" style="border-left-color:{cat['accent']};">
                        <div class="cat-icon">{cat['icon']}</div>
                        <div class="cat-title">{html.escape(cat['name'])}</div>
                        <div class="cat-tag">{count} FAQs &bull; {html.escape(cat['tagline'])}</div>
                        <div class="cat-desc">{html.escape(cat['description'])}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
                st.button(
                    f"Explore {cat['name'].split()[0]} →",
                    key=f"home_cat_{cat['id']}",
                    width="stretch",
                    on_click=navigate_to,
                    args=("📚 Legal FAQ Categories", cat["name"]),
                )

    st.markdown("<br/>", unsafe_allow_html=True)
    st.markdown("<h3 class='section-heading'>Frequently Asked Questions Spotlight</h3>", unsafe_allow_html=True)
    spotlight_ids = {"FAQ-CYB-01", "FAQ-CRM-01", "FAQ-CON-06", "FAQ-LAB-01"}
    for faq in FAQS:
        if faq["id"] in spotlight_ids:
            render_faq_card(faq)


def page_ai_assistant(engine: ForwardChainingEngine) -> None:
    """Render the interactive AI Legal Assistant with Forward Chaining & Chat History."""
    render_hero_banner(
        title="AI Legal Assistant",
        subtitle=(
            "Describe your legal question in plain English. The Forward Chaining Inference Engine "
            "identifies keywords, extracts facts, fires matching IF-THEN rules, and shows its "
            "complete step-by-step reasoning."
        ),
        badge="Forward Chaining Advisory Session",
    )

    # Quick scenario buttons
    st.markdown("**Try a Sample Legal Scenario:**")
    s_cols = st.columns(3)
    for idx, sample in enumerate(SAMPLE_QUESTIONS):
        with s_cols[idx % 3]:
            if st.button(sample["label"], key=f"sample_btn_{idx}", width="stretch"):
                st.session_state.assistant_draft_query = sample["query"]
                st.session_state.pending_auto_run = True
                st.rerun()

    # Input Form
    with st.form("ai_legal_query_form", clear_on_submit=False):
        user_query = st.text_area(
            "Enter your legal question or situation:",
            value=st.session_state.assistant_draft_query,
            height=105,
            placeholder=(
                "Example: I received an online financial scam link and money was transferred "
                "from my account without authorization..."
            ),
        )

        opt_col1, opt_col2 = st.columns([1, 2])
        with opt_col1:
            cat_hint = st.selectbox(
                "Optional Category Hint:",
                options=["Auto-Detect (Recommended)"] + CATEGORY_NAMES,
            )
        with opt_col2:
            fact_options = list(FACT_LEXICON.keys())
            selected_manual_facts = st.multiselect(
                "Optional: Explicitly Add Facts to Working Memory:",
                options=fact_options,
                format_func=lambda fid: f"{FACT_LEXICON[fid]['label']} ({fid})",
                help="Useful for testing exact rule combinations alongside free-text queries.",
            )

        btn_c1, btn_c2, _ = st.columns([1.2, 1.2, 2.6])
        with btn_c1:
            submitted = st.form_submit_button("⚡ Analyze & Run Forward Chaining", type="primary", width="stretch")
        with btn_c2:
            clear_clicked = st.form_submit_button("🗑️ Clear Conversation", width="stretch")

    if clear_clicked:
        st.session_state.chat_history = []
        st.session_state.assistant_draft_query = ""
        st.session_state.pending_auto_run = False
        st.success("Conversation history cleared.")
        st.rerun()

    should_run = submitted or st.session_state.pending_auto_run
    active_query = user_query.strip() if submitted else st.session_state.assistant_draft_query.strip()

    if should_run:
        st.session_state.pending_auto_run = False
        if not active_query and not selected_manual_facts:
            st.warning("Please enter a legal question or select at least one fact to analyze.")
        else:
            st.session_state.assistant_draft_query = active_query
            hint_val = None if cat_hint.startswith("Auto-Detect") else cat_hint
            result: InferenceResult = engine.infer(
                query=active_query or "Manual fact evaluation",
                explicit_facts=selected_manual_facts,
                category_hint=hint_val,
            )
            st.session_state.chat_history.append(
                {
                    "timestamp": datetime.now().strftime("%I:%M %p"),
                    "query": active_query or "(Evaluated from selected facts)",
                    "result": result,
                }
            )

    # Display Latest Result & Full Chat History
    if st.session_state.chat_history:
        st.markdown("---")
        h_col1, h_col2 = st.columns([3, 1])
        with h_col1:
            st.markdown(
                f"<h3 class='section-heading'>Conversation & Inference History ({len(st.session_state.chat_history)})</h3>",
                unsafe_allow_html=True,
            )
        with h_col2:
            if st.button("🗑️ Clear History", key="clear_hist_top", width="stretch"):
                st.session_state.chat_history = []
                st.session_state.assistant_draft_query = ""
                st.rerun()

        # Render most recent interaction expanded, older turns collapsed nicely
        for idx in range(len(st.session_state.chat_history) - 1, -1, -1):
            turn = st.session_state.chat_history[idx]
            is_latest = idx == len(st.session_state.chat_history) - 1
            st.markdown(
                f"""
                <div style="background:#EFF6FF; border:1px solid #BFDBFE; border-radius:12px;
                            padding:0.85rem 1.05rem; margin-top:0.6rem;">
                    <div style="font-size:0.78rem; color:#1E40AF; font-weight:700;">
                        🧑 USER QUERY &bull; {html.escape(turn['timestamp'])}
                    </div>
                    <div style="color:#0F172A; font-size:0.97rem; margin-top:0.25rem;">
                        {html.escape(turn['query'])}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if is_latest:
                render_inference_result(turn["result"])
            else:
                with st.expander(
                    f"View AI Advisory & Reasoning for Turn #{idx + 1} ({turn['result'].primary_category})"
                ):
                    render_inference_result(turn["result"])
    else:
        st.info(
            "Ask any legal question above or click a sample scenario to view keywords, "
            "rule matching, and the Forward Chaining step-by-step trace."
        )

    render_disclaimer(compact=True)


def page_faq_categories() -> None:
    """Render searchable Legal FAQ Categories page powered by Pandas."""
    render_hero_banner(
        title="Legal FAQ Categories & Knowledge Search",
        subtitle=(
            "Browse and search curated educational FAQs across 8 core legal domains. "
            "Filter by category or search keywords to review legal principles and action steps."
        ),
        badge="Structured Legal Knowledge Base",
    )

    df = get_faqs_dataframe()

    f1, f2 = st.columns([1.4, 2])
    with f1:
        options = ["All Categories"] + CATEGORY_NAMES
        default_idx = (
            options.index(st.session_state.selected_faq_category)
            if st.session_state.selected_faq_category in options
            else 0
        )
        selected_cat = st.selectbox(
            "Filter by Legal Category:",
            options=options,
            index=default_idx,
        )
        st.session_state.selected_faq_category = selected_cat

    with f2:
        search_term = st.text_input(
            "Search FAQs (by keyword, question, or legal principle):",
            placeholder="e.g., FIR, unauthorized transfer, refund, deposit, maternity, bail...",
        )

    filtered = df.copy()
    if selected_cat != "All Categories":
        filtered = filtered[filtered["category"] == selected_cat]
        cat_meta = next((c for c in CATEGORIES if c["name"] == selected_cat), None)
        if cat_meta:
            st.markdown(
                f"""
                <div class="advisory-box" style="margin-top:0.4rem;">
                    <strong style="font-size:1.1rem; color:#0D2344;">
                        {cat_meta['icon']} {html.escape(cat_meta['name'])}
                    </strong>
                    <div style="color:#B45309; font-size:0.85rem; font-weight:600; margin:0.2rem 0;">
                        {html.escape(cat_meta['tagline'])}
                    </div>
                    <div style="color:#334155; font-size:0.92rem;">
                        {html.escape(cat_meta['description'])}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    if search_term.strip():
        q = search_term.strip().lower()
        mask = (
            filtered["question"].str.lower().str.contains(q, regex=False)
            | filtered["answer"].str.lower().str.contains(q, regex=False)
            | filtered["keywords_str"].str.lower().str.contains(q, regex=False)
            | filtered["principles_str"].str.lower().str.contains(q, regex=False)
        )
        filtered = filtered[mask]

    st.markdown(f"**Showing {len(filtered)} of {len(df)} Legal FAQs**")

    if filtered.empty:
        st.warning("No FAQs matched your search filter. Try broader keywords or reset to All Categories.")
    else:
        for _, row in filtered.iterrows():
            render_faq_card(row.to_dict())

    with st.expander("📊 View Filtered FAQ Dataset Table (Pandas DataFrame)"):
        st.dataframe(
            filtered[["id", "category", "question", "principles_str", "keywords_str"]].rename(
                columns={
                    "id": "FAQ ID",
                    "category": "Category",
                    "question": "Question",
                    "principles_str": "Key Principles",
                    "keywords_str": "Keywords",
                }
            ),
            width="stretch",
            hide_index=True,
        )

    render_disclaimer(compact=True)


def page_forward_chaining_lab(engine: ForwardChainingEngine) -> None:
    """Interactive Forward Chaining Inference Engine Explorer & Rule Knowledge Base."""
    render_hero_banner(
        title="Forward Chaining Inference Engine Explorer",
        subtitle=(
            "Inspect the rule-based AI architecture behind the system. Test custom combinations "
            "of facts, watch multi-cycle chaining derive intermediate and terminal conclusions, "
            "and browse every IF-THEN rule."
        ),
        badge="Transparent Rule-Based AI Architecture",
    )

    st.markdown("<h3 class='section-heading'>How Forward Chaining Works</h3>", unsafe_allow_html=True)
    st.markdown(
        """
        **Forward Chaining** is a *data-driven* inference strategy used in classical AI expert systems:
        1. **Fact Extraction:** Relevant legal keywords and user inputs populate the **Working Memory** (`WM`).
        2. **Match:** The engine scans all unfired **IF-THEN** rules whose conditions hold in `WM`.
        3. **Conflict Resolution:** Matching rules are prioritized by specificity and priority score.
        4. **Fire & Derive:** Firing a rule adds its **THEN** derived facts into `WM` (which can enable new rules in the next cycle!).
        5. **Fixed Point:** Iteration stops when no further rules can fire, producing a complete, auditable reasoning trace.
        """
    )

    st.markdown("<h3 class='section-heading'>Interactive Fact-to-Rule Sandbox</h3>", unsafe_allow_html=True)
    st.caption(
        "Select initial facts below (for example: 'User reports an online financial scam' + "
        "'Money was transferred without authorization' + 'Incident is recent') to watch multi-hop rule chaining:"
    )

    default_demo = [
        "online_financial_scam",
        "unauthorized_money_transfer",
        "urgent_incident",
    ]
    chosen_facts = st.multiselect(
        "Select Initial Facts for Working Memory:",
        options=list(FACT_LEXICON.keys()),
        default=default_demo,
        format_func=lambda fid: f"[{FACT_LEXICON[fid]['category']}] {FACT_LEXICON[fid]['label']} ({fid})",
    )

    if st.button("▶️ Execute Forward Chaining Simulation", type="primary"):
        if not chosen_facts:
            st.warning("Select at least one initial fact to run the inference simulation.")
        else:
            sim_result = engine.infer(
                query="Simulated Working Memory Input",
                explicit_facts=chosen_facts,
            )
            render_inference_result(sim_result)

    st.markdown("<br/>", unsafe_allow_html=True)
    st.markdown("<h3 class='section-heading'>Predefined IF-THEN Rule Knowledge Base</h3>", unsafe_allow_html=True)

    rules_df = get_rules_dataframe()
    cat_filter = st.selectbox(
        "Filter Rules by Legal Category:",
        options=["All Categories"] + CATEGORY_NAMES,
        key="rules_cat_filter",
    )
    if cat_filter != "All Categories":
        rules_df = rules_df[rules_df["Category"] == cat_filter]

    st.dataframe(
        rules_df[["Rule ID", "Rule Name", "Category", "Priority", "Statement", "THEN Derived Facts"]],
        width="stretch",
        hide_index=True,
    )


def page_legal_awareness() -> None:
    """Render the Legal Awareness & Citizen Rights section."""
    render_hero_banner(
        title="Legal Awareness & Citizen Rights",
        subtitle=(
            "Practical preventive awareness guides designed to help citizens recognize legal "
            "red flags early, preserve critical evidence, and seek timely remedies."
        ),
        badge="Public Legal Literacy",
    )

    cols = st.columns(2)
    for idx, art in enumerate(AWARENESS_ARTICLES):
        with cols[idx % 2]:
            st.markdown(
                f"""
                <div class="advisory-box" style="min-height:255px;">
                    <span class="cat-pill">{html.escape(art['badge'])}</span>
                    <h4 style="color:#0D2344; margin:0.65rem 0 0.35rem 0;">
                        {html.escape(art['title'])}
                    </h4>
                    <div style="font-size:0.8rem; font-weight:600; color:#B45309; margin-bottom:0.45rem;">
                        Domain: {html.escape(art['category'])}
                    </div>
                    <p style="color:#334155; font-size:0.9rem; line-height:1.5;">
                        {html.escape(art['summary'])}
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            with st.expander(f"Actionable Checklist — {art['title']}"):
                st.text(art["tips"])

    st.markdown("<h3 class='section-heading'>Quick Evidence Preservation Checklist</h3>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.info(
            "**Digital & Cyber Incidents**\n\n"
            "- Keep original SMS/email alerts & URLs\n"
            "- Note exact UTR/transaction IDs & timestamps\n"
            "- Do not edit screenshots or wipe devices"
        )
    with c2:
        st.info(
            "**Consumer & Workplace Disputes**\n\n"
            "- Save tax invoices, warranty cards & contracts\n"
            "- Communicate complaints in writing (email)\n"
            "- Retain payslips, offer letters & HR replies"
        )
    with c3:
        st.info(
            "**Tenancy, Family & Personal Safety**\n\n"
            "- Maintain signed lease & rent receipts\n"
            "- Keep medical/injury records safely\n"
            "- Reach out to official legal aid clinics early"
        )

    render_disclaimer(compact=True)


def page_feedback_about_contact() -> None:
    """Render Feedback Form, About Project, and Contact sections."""
    render_hero_banner(
        title="Feedback, About & Contact",
        subtitle=(
            "Share your feedback on the advisory system, review the academic project architecture, "
            "or find contact & legal aid referral information."
        ),
        badge="Project Info & User Feedback",
    )

    tab_fb, tab_about, tab_contact = st.tabs(
        ["📝 User Feedback", "ℹ️ About the Project", "📞 Contact & Legal Aid"]
    )

    with tab_fb:
        st.markdown("<h3 class='section-heading'>Share Your Feedback</h3>", unsafe_allow_html=True)
        with st.form("feedback_form", clear_on_submit=True):
            f_c1, f_c2 = st.columns(2)
            with f_c1:
                fb_name = st.text_input("Your Name (Optional)", placeholder="e.g., Riya Sharma")
                fb_role = st.selectbox(
                    "I am a:",
                    ["Student / Researcher", "Faculty / Evaluator", "General User", "Legal Learner"],
                )
            with f_c2:
                fb_rating = st.slider("Overall Experience Rating (1 = Poor, 5 = Excellent)", 1, 5, 5)
                fb_area = st.selectbox(
                    "Most Helpful Feature:",
                    [
                        "AI Legal Assistant & Inference Trace",
                        "Legal FAQ Categories & Search",
                        "Forward Chaining Engine Explorer",
                        "Legal Awareness Section",
                        "Dashboard Design & Navigation",
                    ],
                )
            fb_comments = st.text_area(
                "Comments or Suggestions:",
                placeholder="Tell us how accurate, clear, or helpful the rule-based reasoning was...",
            )
            fb_submit = st.form_submit_button("Submit Feedback", type="primary")

        if fb_submit:
            if not fb_comments.strip():
                st.warning("Please enter brief comments before submitting feedback.")
            else:
                save_feedback_entry(fb_name, fb_role, fb_rating, fb_area, fb_comments)
                st.success("Thank you! Your feedback has been saved.")

        fb_df = load_feedback_df()
        if not fb_df.empty:
            st.markdown("#### Recent Feedback Summary")
            m1, m2 = st.columns(2)
            with m1:
                st.metric("Total Responses", len(fb_df))
            with m2:
                st.metric("Average Rating", f"{fb_df['Rating'].mean():.1f} / 5.0")
            st.dataframe(fb_df.tail(8).iloc[::-1], width="stretch", hide_index=True)

    with tab_about:
        st.markdown("<h3 class='section-heading'>About This Project</h3>", unsafe_allow_html=True)
        st.write(
            "**Legal FAQ Advisory System Using Forward Chaining Inference Engine** is an "
            "interactive AI expert-system web application built for legal education and academic "
            "demonstration."
        )
        st.markdown(
            """
            - **Core AI Technique:** Rule-Based Forward Chaining Inference Engine (`Working Memory` + multi-cycle `IF-THEN` production rules + conflict resolution).
            - **Frontend Framework:** Streamlit with custom Navy Blue, Crisp White, and Gold styling.
            - **Backend & Data Handling:** Python 3 & Pandas DataFrames for structured FAQ search, rule inspection, and feedback persistence.
            - **Coverage:** 8 core legal domains, 40 structured FAQs, 24+ chained IF-THEN rules, and transparent step-by-step reasoning logs.
            """
        )
        render_disclaimer(compact=False)

    with tab_contact:
        st.markdown("<h3 class='section-heading'>Contact & Legal Aid Guidance</h3>", unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            st.markdown(
                """
                <div class="advisory-box">
                    <h4 style="color:#0D2344; margin-top:0;">Academic & Project Support</h4>
                    <p style="color:#334155; font-size:0.92rem; line-height:1.55;">
                        <strong>Project Title:</strong> Legal FAQ Advisory System Using Forward Chaining Inference Engine<br/>
                        <strong>System Type:</strong> Educational AI Rule-Based Expert System<br/>
                        <strong>Project Email:</strong> legal-advisory-demo@example.edu<br/>
                        <strong>Office Hours:</strong> Monday – Friday, 9:30 AM – 5:00 PM
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown(
                """
                <div class="advisory-box">
                    <h4 style="color:#0D2344; margin-top:0;">When You Need Real Legal Help</h4>
                    <p style="color:#334155; font-size:0.92rem; line-height:1.55;">
                        If you are facing an active dispute, arrest, cyber financial fraud, or safety threat:
                        <br/>• Consult a licensed advocate / bar-registered lawyer in your jurisdiction.
                        <br/>• Contact your local <strong>District Legal Services Authority (DLSA)</strong> or public legal aid clinic.
                        <br/>• For urgent emergencies or cybercrime, contact official national emergency & cybercrime helplines immediately.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )


def main() -> None:
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon="⚖️",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    init_session_state()
    inject_custom_css()

    engine = ForwardChainingEngine()
    selected_page = render_sidebar(engine)

    if selected_page == "🏠 Home Dashboard":
        page_home_dashboard()
    elif selected_page == "🤖 AI Legal Assistant":
        page_ai_assistant(engine)
    elif selected_page == "📚 Legal FAQ Categories":
        page_faq_categories()
    elif selected_page == "⚙️ Forward Chaining Engine":
        page_forward_chaining_lab(engine)
    elif selected_page == "🛡️ Legal Awareness":
        page_legal_awareness()
    elif selected_page == "💬 Feedback, About & Contact":
        page_feedback_about_contact()

    # Global Footer
    st.markdown("---")
    st.caption(
        "⚖️ Legal FAQ Advisory System Using Forward Chaining Inference Engine  •  "
        "General Legal Information for Educational Purposes Only (Not Legal Advice)"
    )


if __name__ == "__main__":
    main()
