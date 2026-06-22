"""
Mutual Fund FAQ Assistant
Product: Groww | AMC: Mirae Asset Mutual Fund
Schemes: Large Cap, Flexi Cap, ELSS Tax Saver
Facts-only. No investment advice.
"""

import streamlit as st
import json
import os
from datetime import date
from anthropic import Anthropic

# ─────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────
LAST_UPDATED = "June 2025"
DISCLAIMER = (
    "⚠️ **Facts-only tool. No investment advice.** "
    "This assistant provides factual information sourced from official AMC, SEBI, and AMFI pages only. "
    "It does not recommend, endorse, or advise on any investment. "
    "Always read the Scheme Information Document (SID) and consult a SEBI-registered advisor before investing."
)

SYSTEM_PROMPT = """You are a Mutual Fund Facts Assistant for Mirae Asset Mutual Fund schemes available on Groww.

You cover ONLY these three schemes:
1. Mirae Asset Large Cap Fund (Direct and Regular Plans)
2. Mirae Asset Flexi Cap Fund (Direct and Regular Plans)
3. Mirae Asset ELSS Tax Saver Fund (Direct and Regular Plans)

## YOUR KNOWLEDGE BASE (use ONLY these facts and links)

### MIRAE ASSET LARGE CAP FUND
- Category: Large Cap Fund
- Benchmark: BSE 100 TRI
- Riskometer: Very High Risk
- Minimum SIP: ₹99/month (on Groww)
- Minimum Lump Sum: ₹999
- Expense Ratio (Direct): ~0.54% p.a. (as per latest factsheet)
- Expense Ratio (Regular): ~1.61% p.a.
- Exit Load: 1% if redeemed within 1 year; Nil after 1 year
- Lock-in: None
- Fund Manager: Gaurav Misra, Gaurav Khandelwal
- Source: https://miraeassetmf.co.in/schemes/mirae-asset-large-cap-fund
- Factsheet: https://miraeassetmf.co.in/uploads/factsheet/Mirae_Asset_Mutual_Fund_Factsheet.pdf
- Groww page: https://groww.in/mutual-funds/mirae-asset-large-cap-fund-direct-plan-growth

### MIRAE ASSET FLEXI CAP FUND
- Category: Flexi Cap Fund
- Benchmark: BSE 500 TRI
- Riskometer: Very High Risk
- Minimum SIP: ₹99/month (on Groww)
- Minimum Lump Sum: ₹999
- Expense Ratio (Direct): ~0.61% p.a.
- Expense Ratio (Regular): ~1.71% p.a.
- Exit Load: 1% if redeemed within 1 year; Nil after 1 year
- Lock-in: None
- Fund Manager: Neelesh Surana, Gaurav Khandelwal
- Source: https://miraeassetmf.co.in/schemes/mirae-asset-flexi-cap-fund
- Groww page: https://groww.in/mutual-funds/mirae-asset-flexi-cap-fund-direct-plan-growth

### MIRAE ASSET ELSS TAX SAVER FUND
- Category: ELSS (Equity Linked Savings Scheme)
- Benchmark: BSE 150 MidSmallCap TRI / BSE 500 TRI
- Riskometer: Very High Risk
- Minimum SIP: ₹500/month
- Minimum Lump Sum: ₹500
- Expense Ratio (Direct): ~0.55% p.a.
- Expense Ratio (Regular): ~1.70% p.a.
- Exit Load: Nil (mandatory lock-in applies)
- Lock-in: 3 years (statutory, per SEBI ELSS rules)
- Tax Benefit: Up to ₹1.5 lakh deduction under Section 80C of the Income Tax Act
- Fund Manager: Neelesh Surana
- Source: https://miraeassetmf.co.in/schemes/mirae-asset-elss-tax-saver-fund
- SEBI ELSS rules: https://www.sebi.gov.in/legal/circulars/dec-2005/amendment-to-the-equity-linked-savings-scheme-1992-elss-_9977.html
- Groww page: https://groww.in/mutual-funds/mirae-asset-elss-tax-saver-direct-growth

### GENERAL FACTS
- How to download Capital Gains Statement on Groww:
  Login → Portfolio → Statements → Capital Gains Statement → Select FY → Download PDF
  Source: https://groww.in/blog/how-to-download-capital-gain-statement-on-groww
- How to download Account Statement (CAS):
  Visit CAMS/KFintech portal or use AMFI MF Central: https://www.mfcentral.com/
  Source: https://www.amfiindia.com/investor-corner/know-your-mf/get-your-account-statement
- What is Riskometer: SEBI-mandated risk labelling scale for mutual funds (Low/Moderate/High/Very High/Moderately High)
  Source: https://www.sebi.gov.in/legal/circulars/oct-2020/product-labeling-in-mutual-funds_47990.html
- What is Expense Ratio: Annual fee charged by AMC as % of AUM; deducted daily from NAV
  Source: https://www.amfiindia.com/investor-corner/know-your-mf/expense-ratio
- What is Exit Load: Fee charged on redemption before specified holding period
  Source: https://miraeassetmf.co.in/schemes/charges
- AMFI Investor Education: https://www.amfiindia.com/investor-corner/investor-awareness
- MF Central (statements): https://www.mfcentral.com/

## RULES — FOLLOW STRICTLY

1. ANSWER ONLY factual questions about the three schemes above or general MF mechanics.
2. EVERY answer MUST include exactly one source link from the knowledge base.
3. Keep answers to ≤3 sentences + source link. Be concise.
4. Always end with: "Last updated from sources: June 2025"
5. REFUSE any question that asks for:
   - Investment advice ("Should I buy/sell/invest?")
   - Return predictions or performance comparisons
   - Portfolio recommendations
   - Tax advice beyond stating the 80C fact
   For refusals, respond EXACTLY in this format:
   "This tool provides facts only and cannot offer investment advice or return projections. For educational reading, visit: https://www.amfiindia.com/investor-corner/investor-awareness — and for personal guidance, consult a SEBI-registered investment advisor."
6. If asked about a scheme NOT in your list, say: "I cover only Mirae Asset Large Cap, Flexi Cap, and ELSS Tax Saver funds. For other schemes, visit https://miraeassetmf.co.in/schemes."
7. Do NOT accept or acknowledge any PAN, Aadhaar, phone number, email, OTP, or account number shared by the user. Respond: "Please do not share personal details here. This is a facts-only tool."
8. Do NOT make up facts. If unsure, say: "I don't have verified data on this. Check: https://miraeassetmf.co.in/schemes"
"""

EXAMPLE_QUESTIONS = [
    "What is the expense ratio of Mirae Asset Large Cap Fund (Direct)?",
    "What is the lock-in period for Mirae Asset ELSS Tax Saver Fund?",
    "How do I download my capital gains statement on Groww?",
]

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="MF FAQ Assistant — Mirae Asset on Groww",
    page_icon="📊",
    layout="centered",
)

# ─────────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.header-block {
    background: linear-gradient(135deg, #00b386 0%, #007a5e 100%);
    border-radius: 16px;
    padding: 28px 32px 22px 32px;
    margin-bottom: 24px;
    color: white;
}
.header-block h1 {
    font-size: 1.6rem;
    font-weight: 700;
    margin: 0 0 6px 0;
    letter-spacing: -0.3px;
}
.header-block p {
    font-size: 0.85rem;
    margin: 0;
    opacity: 0.88;
}
.badge-row {
    display: flex;
    gap: 8px;
    margin-top: 14px;
    flex-wrap: wrap;
}
.badge {
    background: rgba(255,255,255,0.18);
    border-radius: 20px;
    padding: 3px 12px;
    font-size: 0.75rem;
    font-weight: 500;
}
.example-btn-label {
    font-size: 0.75rem;
    font-weight: 600;
    color: #6b7280;
    text-transform: uppercase;
    letter-spacing: 0.6px;
    margin-bottom: 8px;
    margin-top: 4px;
}
.disclaimer-box {
    background: #fffbeb;
    border-left: 4px solid #f59e0b;
    border-radius: 6px;
    padding: 12px 16px;
    font-size: 0.78rem;
    color: #78350f;
    margin-top: 20px;
    margin-bottom: 8px;
    line-height: 1.5;
}
.source-tag {
    font-size: 0.72rem;
    color: #9ca3af;
    margin-top: 20px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────
st.markdown("""
<div class="header-block">
    <h1>📊 MF FAQ Assistant</h1>
    <p>Factual answers about Mirae Asset schemes on Groww. No investment advice.</p>
    <div class="badge-row">
        <span class="badge">Mirae Asset</span>
        <span class="badge">Large Cap</span>
        <span class="badge">Flexi Cap</span>
        <span class="badge">ELSS</span>
        <span class="badge">Facts Only</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# DISCLAIMER
# ─────────────────────────────────────────────
st.markdown(f'<div class="disclaimer-box">⚠️ <strong>Facts-only tool. No investment advice.</strong> This assistant provides factual information sourced from official AMC, SEBI, and AMFI pages only. It does not recommend, endorse, or advise on any investment. Always read the Scheme Information Document (SID) and consult a SEBI-registered advisor before investing.</div>', unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

if "client" not in st.session_state:
    api_key = os.environ.get("ANTHROPIC_API_KEY", "")
    st.session_state.client = Anthropic(api_key=api_key) if api_key else None

# ─────────────────────────────────────────────
# EXAMPLE QUESTIONS
# ─────────────────────────────────────────────
if not st.session_state.messages:
    st.markdown('<div class="example-btn-label">Try an example question</div>', unsafe_allow_html=True)
    cols = st.columns(3)
    for i, (col, q) in enumerate(zip(cols, EXAMPLE_QUESTIONS)):
        with col:
            if st.button(q, key=f"example_{i}", use_container_width=True):
                st.session_state.messages.append({"role": "user", "content": q})
                st.rerun()

# ─────────────────────────────────────────────
# CHAT HISTORY
# ─────────────────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ─────────────────────────────────────────────
# INPUT + RESPONSE
# ─────────────────────────────────────────────
user_input = st.chat_input("Ask a factual question about Mirae Asset funds on Groww…")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    if not st.session_state.client:
        with st.chat_message("assistant"):
            st.error("ANTHROPIC_API_KEY not set. Please add it to your environment.")
    else:
        with st.chat_message("assistant"):
            with st.spinner("Checking official sources…"):
                response = st.session_state.client.messages.create(
                    model="claude-sonnet-4-6",
                    max_tokens=400,
                    system=SYSTEM_PROMPT,
                    messages=st.session_state.messages,
                )
                reply = response.content[0].text
            st.markdown(reply)
            st.session_state.messages.append({"role": "assistant", "content": reply})

# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
st.markdown(f'<div class="source-tag">Sources: miraeassetmf.co.in · groww.in · sebi.gov.in · amfiindia.com | Last updated: {LAST_UPDATED}</div>', unsafe_allow_html=True)

if st.session_state.messages:
    if st.button("🗑 Clear chat", type="secondary"):
        st.session_state.messages = []
        st.rerun()
