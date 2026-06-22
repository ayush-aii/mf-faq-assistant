# 📊 Mutual Fund FAQ Assistant
**Product:** Groww | **AMC:** Mirae Asset Mutual Fund
**Schemes:** Large Cap Fund · Flexi Cap Fund · ELSS Tax Saver Fund

> Facts-only. No investment advice. Sources: AMC, SEBI, AMFI only.

---

## 🚀 Live Demo

**Streamlit Cloud:** *(Deploy using steps below — free hosting)*

---

## 📋 Project Scope

| Item | Detail |
|------|--------|
| Platform | Groww |
| AMC | Mirae Asset Mutual Fund |
| Scheme 1 | Mirae Asset Large Cap Fund |
| Scheme 2 | Mirae Asset Flexi Cap Fund |
| Scheme 3 | Mirae Asset ELSS Tax Saver Fund |
| Source count | 22 URLs (AMC + SEBI + AMFI + Groww) |
| LLM | Claude Sonnet 4.6 (Anthropic) |
| UI | Streamlit |

---

## ⚙️ Setup Instructions

### 1. Clone / Download
```bash
git clone <your-repo-url>
cd mf-faq-assistant
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set your Anthropic API key
```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```
Or create a `.env` file:
```
ANTHROPIC_API_KEY=sk-ant-...
```

### 4. Run locally
```bash
streamlit run app.py
```
Opens at `http://localhost:8501`

### 5. Deploy to Streamlit Cloud (free)
1. Push repo to GitHub
2. Go to https://streamlit.io/cloud → New App
3. Select repo + `app.py`
4. Add `ANTHROPIC_API_KEY` in Secrets (Settings → Secrets)
5. Deploy → get shareable link

---

## 📁 File Structure

```
mf-faq-assistant/
├── app.py              # Main Streamlit app
├── requirements.txt    # Python dependencies
├── sources.csv         # 22 official source URLs
├── sample_qa.md        # 10 sample Q&A pairs
└── README.md           # This file
```

---

## 🔍 How It Works

1. **User asks a factual question** about Mirae Asset schemes
2. **System prompt** (baked into every API call) contains all verified facts + source links from the 22 official URLs
3. **Claude Sonnet 4.6** answers using only that grounded knowledge, ≤3 sentences, with one source link per answer
4. **Refusal logic** is instruction-based: any opinionated/portfolio question triggers a polite redirect to AMFI investor education + SEBI-registered advisor advice
5. **No PII accepted**: system prompt instructs the model to flag and ignore any personal data

---

## ✅ Questions the Assistant Answers

| Question Type | Example |
|---|---|
| Expense ratio | "What is the expense ratio of Mirae Asset Large Cap Fund Direct?" |
| Exit load | "What is the exit load for Mirae Asset Flexi Cap Fund?" |
| Minimum SIP | "What is the minimum SIP for ELSS Tax Saver Fund?" |
| Lock-in | "How long is the lock-in for ELSS?" |
| Riskometer | "What is the riskometer of Mirae Asset Large Cap Fund?" |
| Benchmark | "What is the benchmark of Mirae Asset Flexi Cap Fund?" |
| Statement download | "How do I download capital gains statement on Groww?" |
| General MF concepts | "What is an expense ratio?" / "What is exit load?" |

## ❌ Questions the Assistant Refuses

| Refused Category | Example |
|---|---|
| Investment advice | "Should I invest in ELSS or Large Cap?" |
| Return/performance | "What returns did this fund give in 5 years?" |
| Portfolio advice | "Which fund should I put ₹10,000 in?" |
| Tax advice | "Will I save more tax with ELSS or PPF?" |
| PAN/personal data | Any message containing PAN, Aadhaar, phone, email |

---

## ⚠️ Disclaimer

> **Facts-only tool. No investment advice.**
> This assistant provides factual information sourced from official AMC (Mirae Asset), SEBI, and AMFI pages only. It does not recommend, endorse, or advise on any investment. Expense ratios and other figures are sourced from the latest available factsheets and may change; always verify on the AMC website before investing.
> Always read the Scheme Information Document (SID) and consult a SEBI-registered investment advisor before making any investment decision.
> *Last updated from sources: June 2025*

---

## 📚 Source List

See `sources.csv` for all 22 URLs. Summary:

| Source | Count | Type |
|--------|-------|------|
| miraeassetmf.co.in | 9 | Scheme pages, SIDs, KIMs, Factsheet, Charges |
| groww.in | 5 | Fund pages, help articles |
| sebi.gov.in | 3 | Regulatory circulars (riskometer, ELSS, categorization) |
| amfiindia.com | 3 | Investor education, account statement guide |
| mfcentral.com | 1 | CAS statement portal |

---

## 🧪 Known Limitations

1. **Static knowledge base**: Facts are baked into the system prompt from sources last verified June 2025. Expense ratios change; always cross-check the live factsheet.
2. **No real-time retrieval**: This is a prompt-grounded assistant, not a live-scraping RAG. For a production-grade system, use a vector DB + live factsheet scraper.
3. **3 schemes only**: Covers only Large Cap, Flexi Cap, and ELSS Tax Saver. Other Mirae Asset schemes will be redirected.
4. **English only**: Hindi/regional language queries may produce inconsistent results.
5. **No performance data**: By design, the assistant does not quote NAV, returns, or rankings.

---

## 🎯 Skills Tested

| Skill | Implementation |
|-------|---------------|
| W1 — Thinking Like a Model | System prompt identifies exact fact → answer vs. refuse logic |
| W2 — LLMs & Prompting | Structured instruction prompt, polite refusal template, citation wording |
| W3 — RAGs | Small-corpus retrieval via prompt-grounded knowledge base with verified citations |
