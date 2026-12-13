"""
Reusable UI Components, Theme CSS, and Visual Helpers for the
Legal FAQ Advisory System Using Forward Chaining Inference Engine.
Color Palette: Royal Navy Blue (#0A1D37 / #12315B), Crisp White (#FFFFFF / #F5F8FC),
and Regal Metallic Gold (#D4AF37 / #B8860B).
"""

from __future__ import annotations

import base64
import html
from pathlib import Path
from typing import Dict, List

import streamlit as st

from inference_engine import InferenceResult

ASSETS_DIR = Path(__file__).resolve().parent / "assets"


@st.cache_data(show_spinner=False)
def load_image_base64(filename: str) -> str:
    """Read an image from assets/ and return a base64 data URI string, or empty string."""
    path = ASSETS_DIR / filename
    if not path.exists():
        return ""
    ext = path.suffix.lower().lstrip(".") or "jpeg"
    if ext == "jpg":
        ext = "jpeg"
    data = base64.b64encode(path.read_bytes()).decode("utf-8")
    return f"data:image/{ext};base64,{data}"


def inject_custom_css() -> None:
    """Inject modern blue, white, and gold theme CSS with animations and legal backdrops."""
    pattern_uri = load_image_base64("legal_pattern_bg.jpg")
    hero_uri = load_image_base64("hero_banner.jpg")

    bg_layer = (
        f"linear-gradient(135deg, rgba(244, 247, 252, 0.96), rgba(235, 241, 250, 0.94)), url('{pattern_uri}')"
        if pattern_uri
        else "linear-gradient(135deg, #F4F7FC 0%, #EBF1FA 100%)"
    )
    hero_bg = (
        f"linear-gradient(90deg, rgba(8, 23, 46, 0.94) 0%, rgba(12, 34, 66, 0.84) 55%, rgba(12, 34, 66, 0.45) 100%), url('{hero_uri}')"
        if hero_uri
        else "linear-gradient(135deg, #08172E 0%, #12315B 65%, #1D4A85 100%)"
    )

    css = f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

    :root {{
        --navy-950: #08172E;
        --navy-900: #0D2344;
        --navy-800: #143666;
        --navy-700: #1D4A85;
        --gold-500: #D4AF37;
        --gold-400: #E5C454;
        --gold-600: #A88318;
        --bg-soft: #F4F7FC;
        --card-white: #FFFFFF;
        --text-main: #0F172A;
        --text-muted: #475569;
        --border-soft: #DBE4F0;
    }}

    @keyframes fadeSlideUp {{
        from {{ opacity: 0; transform: translateY(10px); }}
        to {{ opacity: 1; transform: translateY(0); }}
    }}

    @keyframes goldPulse {{
        0%, 100% {{ box-shadow: 0 0 0 0 rgba(212, 175, 55, 0.28); }}
        50% {{ box-shadow: 0 0 0 6px rgba(212, 175, 55, 0); }}
    }}

    .stApp {{
        background-image: {bg_layer};
        background-size: cover;
        background-attachment: fixed;
        font-family: 'Inter', sans-serif;
        color: var(--text-main);
    }}

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {{
        background: linear-gradient(180deg, #08172E 0%, #0E274B 65%, #12315B 100%);
        border-right: 2px solid rgba(212, 175, 55, 0.45);
    }}
    section[data-testid="stSidebar"] * {{
        color: #F8FAFC !important;
    }}
    section[data-testid="stSidebar"] .stRadio > div {{
        gap: 0.35rem;
    }}
    section[data-testid="stSidebar"] label[data-baseweb="radio"] {{
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(212, 175, 55, 0.18);
        border-radius: 10px;
        padding: 0.45rem 0.7rem;
        transition: all 0.2s ease;
    }}
    section[data-testid="stSidebar"] label[data-baseweb="radio"]:hover {{
        background: rgba(212, 175, 55, 0.16);
        border-color: rgba(212, 175, 55, 0.65);
        transform: translateX(3px);
    }}

    /* Hero Banner */
    .legal-hero {{
        background-image: {hero_bg};
        background-size: cover;
        background-position: center right;
        border-radius: 18px;
        padding: 2.2rem 2.4rem;
        color: #FFFFFF;
        border: 1px solid rgba(212, 175, 55, 0.48);
        box-shadow: 0 18px 40px rgba(8, 23, 46, 0.22);
        margin-bottom: 1.4rem;
        animation: fadeSlideUp 0.5s ease-out;
    }}
    .legal-hero .hero-badge {{
        display: inline-block;
        background: rgba(212, 175, 55, 0.2);
        border: 1px solid #D4AF37;
        color: #FDE68A;
        font-size: 0.78rem;
        font-weight: 600;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        padding: 0.28rem 0.75rem;
        border-radius: 999px;
        margin-bottom: 0.75rem;
    }}
    .legal-hero h1 {{
        font-family: 'Playfair Display', Georgia, serif;
        font-size: clamp(1.6rem, 2.7vw, 2.35rem);
        font-weight: 700;
        color: #FFFFFF;
        margin: 0 0 0.6rem 0;
        line-height: 1.22;
    }}
    .legal-hero p {{
        color: #E2E8F0;
        font-size: 1rem;
        max-width: 720px;
        line-height: 1.55;
        margin: 0;
    }}

    /* KPI / Metric Cards */
    .kpi-card {{
        background: #FFFFFF;
        border-radius: 14px;
        padding: 1.15rem 1.25rem;
        border: 1px solid var(--border-soft);
        border-top: 4px solid var(--gold-500);
        box-shadow: 0 6px 18px rgba(15, 23, 42, 0.06);
        transition: transform 0.22s ease, box-shadow 0.22s ease;
        animation: fadeSlideUp 0.45s ease-out;
        height: 100%;
    }}
    .kpi-card:hover {{
        transform: translateY(-4px);
        box-shadow: 0 12px 24px rgba(13, 35, 68, 0.12);
    }}
    .kpi-label {{
        font-size: 0.8rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: var(--text-muted);
    }}
    .kpi-value {{
        font-size: 1.85rem;
        font-weight: 700;
        color: var(--navy-900);
        margin: 0.25rem 0;
    }}
    .kpi-sub {{
        font-size: 0.82rem;
        color: #64748B;
    }}

    /* Category Cards */
    .cat-card {{
        background: #FFFFFF;
        border: 1px solid var(--border-soft);
        border-left: 5px solid var(--navy-800);
        border-radius: 14px;
        padding: 1.15rem 1.2rem;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05);
        transition: all 0.25s ease;
        animation: fadeSlideUp 0.5s ease-out;
        min-height: 155px;
    }}
    .cat-card:hover {{
        border-left-color: var(--gold-500);
        transform: translateY(-3px);
        box-shadow: 0 10px 24px rgba(13, 35, 68, 0.12);
    }}
    .cat-icon {{
        font-size: 1.65rem;
        margin-bottom: 0.35rem;
    }}
    .cat-title {{
        font-size: 1.03rem;
        font-weight: 700;
        color: var(--navy-900);
        margin-bottom: 0.25rem;
    }}
    .cat-tag {{
        font-size: 0.8rem;
        font-weight: 600;
        color: var(--gold-600);
        margin-bottom: 0.45rem;
    }}
    .cat-desc {{
        font-size: 0.86rem;
        color: var(--text-muted);
        line-height: 1.45;
    }}

    /* Advisory & Trace Cards */
    .advisory-box {{
        background: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-left: 6px solid var(--gold-500);
        border-radius: 14px;
        padding: 1.35rem 1.45rem;
        box-shadow: 0 10px 26px rgba(13, 35, 68, 0.09);
        margin: 0.8rem 0 1rem 0;
        animation: fadeSlideUp 0.35s ease-out;
    }}
    .advisory-header {{
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        justify-content: space-between;
        gap: 0.6rem;
        margin-bottom: 0.75rem;
    }}
    .cat-pill {{
        display: inline-block;
        background: linear-gradient(90deg, #0D2344, #1D4A85);
        color: #FFFFFF;
        font-size: 0.78rem;
        font-weight: 600;
        padding: 0.3rem 0.8rem;
        border-radius: 999px;
        border: 1px solid rgba(212, 175, 55, 0.6);
    }}
    .kw-pill {{
        display: inline-block;
        background: #FEF9C3;
        color: #854D0E;
        border: 1px solid #FDE047;
        font-size: 0.76rem;
        font-weight: 600;
        padding: 0.18rem 0.58rem;
        border-radius: 999px;
        margin: 0.15rem 0.25rem 0.15rem 0;
    }}
    .fact-pill {{
        display: inline-block;
        background: #EFF6FF;
        color: #1E3A8A;
        border: 1px solid #BFDBFE;
        font-size: 0.77rem;
        font-weight: 600;
        padding: 0.2rem 0.6rem;
        border-radius: 8px;
        margin: 0.15rem 0.25rem 0.15rem 0;
    }}
    .derived-pill {{
        display: inline-block;
        background: #ECFDF5;
        color: #065F46;
        border: 1px solid #A7F3D0;
        font-size: 0.77rem;
        font-weight: 600;
        padding: 0.2rem 0.6rem;
        border-radius: 8px;
        margin: 0.15rem 0.25rem 0.15rem 0;
    }}

    /* Forward Chaining Step Card */
    .trace-step {{
        background: #F8FAFC;
        border: 1px solid #CBD5E1;
        border-left: 5px solid #1D4A85;
        border-radius: 12px;
        padding: 1rem 1.15rem;
        margin-bottom: 0.8rem;
        animation: fadeSlideUp 0.4s ease-out;
    }}
    .trace-step-title {{
        font-weight: 700;
        color: #0D2344;
        font-size: 0.96rem;
        margin-bottom: 0.35rem;
    }}
    .trace-rule-stmt {{
        background: #0D2344;
        color: #F8FAFC;
        font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
        font-size: 0.82rem;
        padding: 0.65rem 0.85rem;
        border-radius: 8px;
        border-left: 4px solid #D4AF37;
        margin: 0.45rem 0;
        line-height: 1.45;
    }}

    /* Disclaimer Banner */
    .disclaimer-box {{
        background: linear-gradient(90deg, #FFFBEB, #FEF3C7);
        border: 1px solid #F59E0B;
        border-left: 5px solid #B45309;
        border-radius: 10px;
        padding: 0.8rem 1rem;
        color: #78350F;
        font-size: 0.86rem;
        line-height: 1.45;
        margin: 0.8rem 0;
    }}

    /* Buttons */
    div.stButton > button[kind="primary"] {{
        background: linear-gradient(90deg, #0D2344 0%, #1D4A85 100%);
        color: #FFFFFF;
        border: 1px solid #D4AF37;
        border-radius: 10px;
        font-weight: 600;
        transition: all 0.2s ease;
    }}
    div.stButton > button[kind="primary"]:hover {{
        background: linear-gradient(90deg, #143666 0%, #255BA3 100%);
        border-color: #FDE047;
        transform: translateY(-1px);
    }}

    .section-heading {{
        font-family: 'Playfair Display', Georgia, serif;
        color: #0D2344;
        font-weight: 700;
        border-bottom: 2px solid #D4AF37;
        padding-bottom: 0.35rem;
        margin-bottom: 0.9rem;
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)


def render_disclaimer(compact: bool = False) -> None:
    """Render the mandatory educational legal disclaimer."""
    if compact:
        st.markdown(
            """
            <div class="disclaimer-box">
                <strong>Educational Disclaimer:</strong> This system provides general legal
                information for educational purposes only and does <strong>not</strong> replace
                professional advice from a qualified lawyer.
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            """
            <div class="disclaimer-box">
                <strong>Important Legal Disclaimer:</strong> This application ("Legal FAQ Advisory
                System Using Forward Chaining Inference Engine") provides general legal information
                for <strong>educational and academic demonstration purposes only</strong>. It does
                not constitute formal legal advice, create an attorney-client relationship, or
                replace consultation with a qualified lawyer or statutory legal aid authority.
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_hero_banner(title: str, subtitle: str, badge: str = "AI Rule-Based Expert System") -> None:
    """Render the top navy-and-gold hero banner."""
    st.markdown(
        f"""
        <div class="legal-hero">
            <div class="hero-badge">⚖️ {html.escape(badge)}</div>
            <h1>{html.escape(title)}</h1>
            <p>{html.escape(subtitle)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_inference_result(result: InferenceResult) -> None:
    """Render the complete AI advisory conclusion, matched keywords, guidance, and step-by-step trace."""
    kw_html = "".join(
        f"<span class='kw-pill'>{html.escape(kw)}</span>"
        for kw in (result.matched_keywords or ["general legal query"])
    )
    facts_html = "".join(
        f"<span class='fact-pill'>✓ {html.escape(ef.label)}</span>"
        for ef in result.extracted_facts
    ) or "<span class='fact-pill'>No predefined atomic facts matched</span>"

    rules_count = len(result.steps)
    st.markdown(
        f"""
        <div class="advisory-box">
            <div class="advisory-header">
                <span class="cat-pill">📂 Category: {html.escape(result.primary_category)}</span>
                <span style="font-size:0.84rem; color:#475569; font-weight:600;">
                    ⚡ {rules_count} Rule(s) Fired &bull; {len(result.final_working_memory)} Fact(s) in Working Memory
                </span>
            </div>
            <div style="font-size:1.05rem; font-weight:700; color:#0D2344; margin-bottom:0.45rem;">
                Advisory Conclusion
            </div>
            <div style="color:#1E293B; line-height:1.58; margin-bottom:0.85rem;">
                {html.escape(result.summary_conclusion)}
            </div>
            <div style="margin-bottom:0.5rem;">
                <strong style="font-size:0.83rem; color:#475569;">Identified Keywords:</strong><br/>
                {kw_html}
            </div>
            <div>
                <strong style="font-size:0.83rem; color:#475569;">Extracted Initial Facts:</strong><br/>
                {facts_html}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if result.consolidated_guidance:
        st.markdown("#### Recommended General Next Steps")
        for idx, step_text in enumerate(result.consolidated_guidance, start=1):
            st.markdown(f"**{idx}.** {step_text}")

    # Step-by-step Forward Chaining Inference Trace
    with st.expander("🔍 View Step-by-Step Forward Chaining Inference Process", expanded=True):
        st.caption(
            "How the Forward Chaining Engine reasoned from extracted facts to final conclusions:"
        )
        init_wm = (
            ", ".join(result.initial_working_memory)
            if result.initial_working_memory
            else "∅ (empty — keyword/FAQ fallback used)"
        )
        final_wm = (
            ", ".join(result.final_working_memory)
            if result.final_working_memory
            else "∅"
        )
        c1, c2 = st.columns(2)
        with c1:
            st.info(f"**Initial Working Memory:** `{init_wm}`")
        with c2:
            st.success(f"**Final Working Memory:** `{final_wm}`")

        if not result.steps:
            st.warning(
                "No strict IF-THEN rule conditions were satisfied by the current facts. "
                "Try adding more specific facts or selecting fact checkboxes to observe multi-step chaining."
            )
        else:
            for step in result.steps:
                derived_html = "".join(
                    f"<span class='derived-pill'>+ {html.escape(df)}</span>"
                    for df in step.newly_derived_facts
                ) or "<span class='derived-pill'>Conclusion emitted</span>"

                cond_text = ", ".join(step.matched_conditions)
                st.markdown(
                    f"""
                    <div class="trace-step">
                        <div class="trace-step-title">
                            Step {step.step_number} (Cycle {step.cycle}) &mdash;
                            [{html.escape(step.rule_id)}] {html.escape(step.rule_name)}
                        </div>
                        <div style="font-size:0.84rem; color:#334155;">
                            <strong>Matched Conditions:</strong> <code>{html.escape(cond_text)}</code>
                        </div>
                        <div class="trace-rule-stmt">{html.escape(step.if_then_statement)}</div>
                        <div style="font-size:0.84rem; color:#334155; margin-top:0.35rem;">
                            <strong>Legal Basis:</strong> {html.escape(step.legal_basis)}
                        </div>
                        <div style="margin-top:0.4rem;">
                            <strong style="font-size:0.82rem; color:#065F46;">Newly Derived Facts Added to Working Memory:</strong><br/>
                            {derived_html}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    if result.matched_faqs:
        with st.expander(f"📚 Related Legal FAQs ({len(result.matched_faqs)})", expanded=False):
            for faq in result.matched_faqs:
                st.markdown(f"**[{faq['id']}] {faq['question']}**  \n*{faq['category']}*")
                st.write(faq["answer"])
                st.divider()


def render_faq_card(faq: Dict) -> None:
    """Render an individual FAQ card inside an expander."""
    with st.expander(f"📌 {faq['question']}  ·  [{faq['id']}]"):
        st.markdown(faq["answer"])
        principles = "  |  ".join(f"`{p}`" for p in faq.get("key_principles", []))
        if principles:
            st.markdown(f"**Key Legal Principles:** {principles}")
        steps = faq.get("action_steps", [])
        if steps:
            st.markdown("**General Action Steps:**")
            for idx, s in enumerate(steps, start=1):
                st.markdown(f"{idx}. {s}")
        kws = ", ".join(faq.get("keywords", []))
        st.caption(f"Keywords: {kws}")
