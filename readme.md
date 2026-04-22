# 🛡️ LoanGuard AI — Predatory Loan Detector

> Upload any loan agreement. AI detects predatory clauses and explains them in plain English so anyone can understand what they're signing.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-red?logo=streamlit)
![HuggingFace](https://img.shields.io/badge/HuggingFace-BART--MNLI-yellow?logo=huggingface)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 🎯 The Problem

Millions of people — particularly those in financial stress — sign predatory loan agreements they don't understand. Hidden clauses like balloon payments, confession of judgment, and wage assignments can lead to devastating financial harm. Generic legal review is expensive and inaccessible.

**LoanGuard AI makes loan document analysis available to everyone, for free.**

---

## ✨ Features

| Feature | Details |
|---|---|
| 📄 Document upload | PDF, DOCX, TXT |
| 🔍 Rule-based detection | 15+ known predatory clause patterns |
| 🤖 AI detection | Zero-shot NLP (facebook/bart-large-mnli) catches novel phrasing |
| 📊 Risk scoring | 0–100 risk score with Critical / High / Medium / Low levels |
| 💬 Plain English | Every flagged clause explained in simple language |
| ✅ Recommendations | Actionable steps for each finding |
| ⬇️ Report export | Download full analysis as a TXT report |

---

## 🏗️ How It Works

```
📄 Upload Loan Document
        ↓
📝 Text Extraction (pdfplumber / python-docx)
        ↓
┌───────────────────────────────────┐
│  Layer 1: Rule-Based Scanning     │  ← 15 regex patterns for known clauses
│  Layer 2: Zero-Shot NLP (BART)    │  ← Catches novel predatory phrasing
└───────────────────────────────────┘
        ↓
📊 Risk Score Computation (weighted by severity)
        ↓
💬 Plain-English Explanations + Recommendations
        ↓
⬇️ Downloadable Report
```

---

## 🚨 Clauses Detected

**High Risk (score +25 each)**
- Balloon Payment
- Prepayment Penalty
- Confession of Judgment
- Wage Assignment
- Mandatory Arbitration / Class Action Waiver
- Excessive APR (>36%)
- Automatic Loan Rollover

**Medium Risk (score +10 each)**
- Variable Rate with No Cap
- Single-Premium Credit Insurance
- Hidden Origination Fees
- Negative Amortization
- Yield Spread Premium
- Aggressive Acceleration Clause

**Low Risk (score +4 each)**
- Excessive Late Fees
- Cross-Default Clause
- Unilateral Contract Modification

---

## 🛠️ Local Setup

```bash
git clone https://github.com/bibinthomas123/loan-guard.git
cd loanguard

python -m venv venv
source venv/bin/activate

pip install -r requirements.txt

streamlit run app.py
```

App runs at `http://localhost:8501` 🎉

Try the included sample: `loan sample.txt`

---

## 📦 Tech Stack

| Component | Technology |
|---|---|
| UI | Streamlit |
| NLP Model | facebook/bart-large-mnli (zero-shot) |
| Pattern Engine | Python regex (re module) |
| PDF parsing | pdfplumber |
| DOCX parsing | python-docx |
| ML framework | HuggingFace Transformers + PyTorch |

---

## 🗂️ Project Structure

```
loan-guard/
├── app.py                         # Streamlit UI
├── requirements.txt
├── README.md
├── loan sample.txt
└── utils/
    ├── extractor.py               # Document → plain text
    ├── analyzer.py                # Detection engine (rules + NLP)
    ├── explainer.py               # Plain English clause explanations
    └── scorer.py                  # Risk score computation
```

---

## ⚠️ Disclaimer

LoanGuard AI is an educational tool and does not constitute legal or financial advice. Always consult a qualified attorney before signing any loan agreement.

---

## 📄 License

MIT © 2024 — free to use, fork, and deploy.