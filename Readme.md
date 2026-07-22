# 🛡️ Enterprise Multi-Framework GRC & Audit Automation Engine

[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI Enterprise](https://img.shields.io/badge/FastAPI-0.118-009688?style=flat&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![OpenAI GPT-4](https://img.shields.io/badge/OpenAI-GPT--4_Engine-412991?style=flat&logo=openai&logoColor=white)](https://openai.com/)
[![ReportLab](https://img.shields.io/badge/ReportLab-PDF_Generation-DA291C?style=flat)](https://www.reportlab.com/)
[![python-docx](https://img.shields.io/badge/python--docx-DOCX_Engine-2B579A?style=flat&logo=microsoft-word&logoColor=white)](https://python-docx.readthedocs.io/)
[![Pydantic V2](https://img.shields.io/badge/Pydantic-Validation-E92063?style=flat&logo=pydantic&logoColor=white)](https://docs.pydantic.dev/)
[![Compliance Frameworks](https://img.shields.io/badge/40+_Frameworks-ISO_27001_%7C_SOC_2_%7C_NIST_%7C_GDPR_%7C_TISAX-blue?style=flat)]()

An enterprise-grade **Multi-Framework Governance, Risk & Compliance (GRC) & Audit Automation Engine** developed for **C*****x Limited (London)**. 

The platform automates the end-to-end generation of certification-ready audit documentation across **40+ global compliance frameworks** (including **ISO 27001, SOC 2, NIST CSF, GDPR, TISAX, NIS2, ASCS, and IATF 16949**) in under **3 minutes** (reducing traditional consulting costs by 95% from €30,000 to €2,500). 

Powered by **FastAPI**, **OpenAI GPT-4**, **Pydantic V2**, **ReportLab**, and **python-docx**, the engine produces complete audit-ready packages for Stage 1 & Stage 2 accreditation across major certification bodies (**BSI, TÜV, DEKRA, SGS**).

---

## 📸 Generated Audit Reports & Dashboards Preview

| Executive Summary Report | ISMS & Profile Foundation |
| :---: | :---: |
| ![Executive Summary](assets/Exec.jfif) | ![ISMS Profile](assets/prof.jfif) |

| Risk Assessment & Threat Matrix ($5 \times 5$) | Technical Controls & Statement of Applicability |
| :---: | :---: |
| ![Risk Register](assets/risk.jfif) | ![Technical Controls](assets/tech.jfif) |

---

## ⚡ Business Impact & Performance Metrics

| Metric | Traditional Consulting | Multi-Framework AI Automation Engine |
| :--- | :--- | :--- |
| **Cost Per Client** | €15,000 – €30,000 | **€2,500 annually (95% cost reduction)** |
| **Time to Completion** | 6+ months | **3 minutes automated generation** |
| **Framework Support** | Single framework siloes | **40+ frameworks (ISO 27001, SOC 2, NIST, GDPR, TISAX, NIS2, IATF 16949)** |
| **Audit Readiness** | Dependent on consultant availability | **Stage 1 & Stage 2 Audit Ready (BSI, TÜV, DEKRA, SGS)** |
| **Risk & Control Modeling** | Subjective estimation | **Quantitative (SLE, ALE, ACS) + Qualitative (5x5 Matrix)** |

---

## 🎯 Key Core Features

- 🌐 **40+ Framework Multi-Compliance Support**: Seamlessly generates governance policies, control matrices, and risk assessments tailored for ISO 27001:2022, SOC 2 Type II, NIST CSF, GDPR, TISAX, NIS2, ASCS, and IATF 16949.
- 📜 **Complete ISMS & GRC Foundation**: Automatically drafts Scope Statements, Leadership Commitments, Information Security Policies, and Risk Assessment Methodologies using standard $5 \times 5$ risk matrices.
- 📊 **Pre-Populated Risk Register & Threat Analysis**: Generates comprehensive risk registries featuring Cloud/SaaS threat scenarios, vulnerability vectors, Single Loss Expectancy (SLE), Annualized Loss Expectancy (ALE), and residual risk scoring.
- 📋 **Full Control Mapping & Statement of Applicability (SoA)**: Automatically compiles justifications, implementation statuses, and controls legends across all regulatory requirements (including all 93 ISO 27001 Annex A controls).
- 📑 **Mandatory Policies & Operational Procedures**: Produces complete operational documents (Document Control, Change Management, Access Control, Password Policy, Incident Response).
- 🏆 **Stage 1 & Stage 2 Audit Success Packages**: Includes auditor Q&A prep sheets, internal audit schedules, and management review templates tailored for accredited bodies (BSI, TÜV, DEKRA, SGS).
- 📄 **Multi-Format Document Generation**: Emits branded, publication-quality **PDF reports** (via ReportLab flowables) and **editable Word documents** (`.docx` via `python-docx`).

---

## 🏗️ Platform Architecture

```text
┌───────────────────────────────┐
│ Client Organization Profile & │ (FastAPI REST API / JSON Payload)
│ Multi-Framework Context Data  │ (ISO 27001, SOC 2, NIST, TISAX, etc.)
└───────────────┬───────────────┘
                │
                ▼
┌───────────────────────────────┐
│ Pydantic V2 Data Validation   │ (Strict Schema Enforcement & Type Guard)
└───────────────┬───────────────┘
                │
                ▼
┌───────────────────────────────┐
│ OpenAI GPT-4 Generation Engine│ (Structured JSON Generation & Risk Formulas:
└───────────────┬───────────────┘  SLE, ALE, ACS, Residual Risk)
                │
        ┌───────┴───────────────────────────────┐
        │                                       │
        ▼                                       ▼
┌───────────────────────────────┐       ┌───────────────────────────────┐
│ ReportLab Engine              │       │ python-docx Engine            │
│ (Flowable Multi-Page PDFs)    │       │ (Editable DOCX GRC Policies)  │
└───────────────┬───────────────┘       └───────────────┬───────────────┘
                │                                       │
                └───────────────────┬───────────────────┘
                                    │
                                    ▼
                        ┌───────────────────────┐
                        │ Audit-Ready Packages  │
                        │ (Stage 1 & Stage 2)   │
                        └───────────────────────┘
```

---

## 📁 Repository Structure

```text
audit-bot/
├── Audit.py                   # FastAPI application endpoints, Pydantic schemas, & DOCX builder
├── pdf_generator.py           # ReportLab PDF generation engine (ISMS & SoA flowables)
├── assets/                    # Document logos, headers, and report previews
│   ├── Exec.jfif              # Executive Summary report preview
│   ├── prof.jfif              # ISMS Foundation report preview
│   ├── risk.jfif              # Risk Register & 5x5 Matrix preview
│   └── tech.jfif              # Technical Controls & SoA preview
├── requirements.txt           # Python dependencies (FastAPI, OpenAI, ReportLab, python-docx)
├── .env.example               # Environment configuration template
├── .gitignore                 # Git exclusion rules for generated reports, keys, and logs
└── README.md                  # Enterprise platform documentation
```

---

## 🚀 Quick Start Guide

### 1. Prerequisites
- **Python 3.10+**
- **OpenAI API Key** (GPT-4 access)

### 2. Installation & Setup

```bash
# 1. Clone the repository
git clone https://github.com/AizazUsman171/Enterprise-GRC-Audit-Automation-Engine.git
cd Enterprise-GRC-Audit-Automation-Engine

# 2. Create & Activate Virtual Environment
python -m venv venv
# On Windows:
.\venv\Scripts\Activate.ps1
# On Linux/Mac:
source venv/bin/activate

# 3. Install Dependencies
pip install -r requirements.txt
```

### 3. Environment Configuration

Create a `.env` file in the root directory (or copy `.env.example`):

```env
OPENAI_API_KEY=your_openai_api_key_here
PORT=8000
HOST=0.0.0.0
REPORTS_DIR=reports
```

### 4. Running the Server

Start the FastAPI application with Uvicorn:

```bash
uvicorn Audit:app --host 0.0.0.0 --port 8000 --reload
```

The interactive API documentation will be available at:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for details.
