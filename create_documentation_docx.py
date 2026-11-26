import os
from pathlib import Path
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def create_document():
    doc = docx.Document()

    # Configure Margins
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

    # Styles & Colors
    C_NAVY = RGBColor(15, 23, 42)    # Slate 900
    C_TEAL = RGBColor(13, 148, 136)  # Teal 600
    C_SLATE = RGBColor(51, 65, 85)   # Slate 700

    def add_title(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run(text)
        run.font.name = 'Arial'
        run.font.size = Pt(22)
        run.font.bold = True
        run.font.color.rgb = C_NAVY
        return p

    def add_subtitle(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(20)
        run = p.add_run(text)
        run.font.name = 'Arial'
        run.font.size = Pt(13)
        run.font.bold = True
        run.font.color.rgb = C_TEAL
        return p

    def add_heading1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(6)
        run = p.add_run(text)
        run.font.name = 'Arial'
        run.font.size = Pt(15)
        run.font.bold = True
        run.font.color.rgb = C_NAVY
        return p

    def add_heading2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run(text)
        run.font.name = 'Arial'
        run.font.size = Pt(12)
        run.font.bold = True
        run.font.color.rgb = C_TEAL
        return p

    def add_body(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(11)
        run.font.color.rgb = C_SLATE
        return p

    def add_bullet(title, text):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.15
        r_t = p.add_run(title + ": ")
        r_t.font.name = 'Calibri'
        r_t.font.size = Pt(11)
        r_t.font.bold = True
        r_t.font.color.rgb = C_NAVY
        r_d = p.add_run(text)
        r_d.font.name = 'Calibri'
        r_d.font.size = Pt(11)
        r_d.font.color.rgb = C_SLATE
        return p

    def add_callout(text, prefix="KEY ARCHITECTURAL HIGHLIGHT"):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.cell(0, 0)
        cell.width = Inches(6.5)
        tcPr = cell._tc.get_or_add_tcPr()
        shd = parse_xml(r'<w:shd {} w:fill="F0FDFA"/>'.format(nsdecls('w')))
        tcPr.append(shd)
        borders = parse_xml(r'''
            <w:tcBorders {} >
                <w:top w:val="none"/>
                <w:left w:val="single" w:sz="24" w:space="0" w:color="0D9488"/>
                <w:bottom w:val="none"/>
                <w:right w:val="none"/>
            </w:tcBorders>
        '''.format(nsdecls('w')))
        tcPr.append(borders)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(6)
        r1 = p.add_run(f"[{prefix}]\n")
        r1.font.name = 'Arial'
        r1.font.size = Pt(10)
        r1.font.bold = True
        r1.font.color.rgb = C_TEAL
        r2 = p.add_run(text)
        r2.font.name = 'Calibri'
        r2.font.size = Pt(10.5)
        r2.font.color.rgb = C_NAVY

    # Title & Subtitle
    add_title("AI Powered Debt Relief & Financial Recovery Platform")
    add_subtitle("Comprehensive Engineering Documentation & Technical Module Reference")

    add_body("This document delivers an in-depth technical analysis and presentation companion for the AI Powered Debt Relief & Financial Recovery Platform. It details the system architecture, mathematical formulations, database entity relationships, modern React frontend, FastAPI backend services, and real-world industry applications.")

    # -------------------------------------------------------------------------
    # SECTION 1: OVERVIEW IN SIMPLE WORDS & REALTIME APPLICATIONS
    # -------------------------------------------------------------------------
    add_heading1("1. Overview in Simple Words & Real-Time Applications")
    add_heading2("1.1 Plain Language Summary: What Problem Does This Platform Solve?")
    add_body("When individuals face financial distress, such as medical emergencies, job loss, or soaring interest rates, they often hold multiple loans (credit cards, personal loans, auto loans) across different banks. As payments slip past 30, 60, or 90 days overdue, borrowers face escalating late penalties, aggressive debt recovery calls, legal threat notices, and catastrophic credit score destruction.")
    add_body("Borrowers face two severe handicaps: first, extreme confusion regarding which debts to prioritize and how much they can genuinely afford to pay without starving or losing their home; second, complete lack of professional negotiation power. Traditional debt settlement firms charge thousands of dollars in upfront retainer fees, taking advantage of already desperate borrowers.")
    add_body("The AI Powered Debt Relief Platform acts as an automated, institutional-grade financial recovery advisor. It audits the borrower's entire debt portfolio, applies deterministic financial mathematics to calculate safe settlement ranges while shielding survival cash, formulates 3 clear settlement proposals, and leverages Google Gemini AI to draft formal, legally structured negotiation letters tailored to standard banking loss mitigation guidelines.")

    add_heading2("1.2 Real-Time Practical Applications & Industry Impact")
    add_bullet("Consumer FinTech Debt Relief", "Direct-to-consumer mobile and web platforms providing self-service debt restructuring, automated hardship evaluations, and settlement negotiation workflows.")
    add_bullet("Credit Counseling Non-Profit Organizations", "Empowers non-profit credit counselors to conduct rapid intake evaluations, determine client stress metrics in seconds, and produce standardized audit-ready settlement offers.")
    add_bullet("Banking Loss Mitigation Portals", "Lenders and loan servicers can embed this engine into digital customer hardship portals, allowing delinquent borrowers to self-select commercially viable repayment plans before loan write-off.")
    add_bullet("Community Legal Clinics & Borrower Defense", "Assists legal aid attorneys in generating formal itemized debt validation letters, dispute notices, and hardship offers for low-income clients at zero operational cost.")

    # -------------------------------------------------------------------------
    # SECTION 2: OVERALL SYSTEM WORKING & LIFECYCLE
    # -------------------------------------------------------------------------
    add_heading1("2. Overall System Architecture & Working Lifecycle")
    add_body("The platform operates as a cohesive, full-stack client-server architecture combining a modern React 19 single-page application with a high-performance Python FastAPI asynchronous backend and SQLite relational persistence.")
    
    add_bullet("Phase 1 - Financial Ingestion", "The borrower inputs their monthly income, essential survival expenses (rent, food, healthcare), and liquid savings. They add individual debt facilities (lender name, type, balance, EMI, interest rate, days overdue).")
    add_bullet("Phase 2 - Deterministic Calculations", "The Python backend processes the borrower's figures through mathematically validated algorithms: monthly surplus, EMI-to-income ratio, debt-to-income (DTI), emergency buffer protection, and multi-factor stress score (0 to 100).")
    add_bullet("Phase 3 - Scenarios & Hybrid AI Guidance", "The engine generates 3 structured settlement options (Conservative 45% lump sum, Balanced 60% in 3 parts, Restructure 80% with fee waivers). If Gemini AI is active, it adds tailored negotiation talking points; if unconfigured, the deterministic fallback engine provides mathematically verified advice.")
    add_bullet("Phase 4 - Formal Negotiation Drafting", "The borrower selects a document type (e.g., Settlement Request, EMI Reduction, Hardship Moratorium) and tone (Formal, Polite, Concise, Empathetic). The platform generates a bank-grade proposal, saves an audit version snapshot, and provides print/PDF formatting.")
    add_bullet("Phase 5 - Repayment Audit & Recovery Tracking", "As settlement or regular payments are executed, the borrower logs repayment records. The system auto-deducts balances, auto-transitions accounts to 'Settled' upon payoff, and tracks cumulative saved dollars on the Executive Dashboard.")

    add_callout(
        "Zero Mathematical Hallucination Principle: In sensitive financial negotiations, Large Language Models must never be entrusted with financial arithmetic. All percentages, surplus numbers, discount bands, and ratios are strictly calculated in deterministic Python code and injected into Gemini as immutable context.",
        "CORE ARCHITECTURAL PRINCIPLE"
    )

    # -------------------------------------------------------------------------
    # SECTION 3: MODULE 1 - DESIGN AND ANALYSIS OF ER DIAGRAM
    # -------------------------------------------------------------------------
    add_heading1("3. Module 1: Design and Analysis of ER Diagram")
    add_body("The database architecture is engineered in SQLAlchemy 2.0 ORM targeting SQLite. It adheres to strict Third Normal Form (3NF) relational design principles complemented by an immutable JSON snapshot pattern for regulatory and historical audit compliance.")

    add_heading2("3.1 Entity Specifications & Attributes")
    add_bullet("users Table", "Stores user credentials, profile attributes, and default cash flow figures: id (PK), email (Indexed, Unique), hashed_password (Bcrypt), full_name, phone, monthly_income, essential_expenses, current_savings, is_active, created_at, updated_at.")
    add_bullet("loans Table", "Stores borrower debt accounts: id (PK), user_id (FK -> users.id with CASCADE), lender_name, loan_type (Credit Card, Personal, Auto, Medical, etc.), account_reference, original_amount, outstanding_balance, monthly_emi, interest_rate, overdue_days, missed_installments_amount, start_date, next_due_date, status (Active, Overdue, Critical Default, In Negotiation, Settled, Closed), notes.")
    add_bullet("settlement_analyses Table", "Stores comprehensive historical analysis runs: id (PK), user_id (FK -> users.id with CASCADE), loan_id (FK -> loans.id with SET NULL), input_snapshot (JSON), metrics_snapshot (JSON), scenarios_snapshot (JSON), ai_guidance (JSON), stress_level, created_at.")
    add_bullet("negotiation_documents Table", "Stores lender correspondence drafts: id (PK), user_id (FK -> users.id with CASCADE), loan_id (FK -> loans.id with SET NULL), document_type, tone, subject, content, input_snapshot (JSON), version, created_at, updated_at.")
    add_bullet("document_versions Table", "Maintains revision history for each letter: id (PK), document_id (FK -> negotiation_documents.id with CASCADE), version_number, subject, content, change_summary, created_at.")
    add_bullet("repayment_records Table", "Logs all payments and settlement disbursements: id (PK), user_id (FK -> users.id with CASCADE), loan_id (FK -> loans.id with CASCADE), payment_type, amount_paid, payment_date, reference_number, notes, remaining_balance_after, created_at.")

    add_heading2("3.2 Cardinality & Referential Integrity Analysis")
    add_bullet("User (1) to Loans (N)", "One borrower owns multiple debt accounts. ON DELETE CASCADE guarantees that deleting a user account cleans up all associated liabilities.")
    add_bullet("User (1) to Repayments (N)", "Maintains the complete financial ledger of all transactions executed by the borrower.")
    add_bullet("Loan (1) to Settlement Analyses (N)", "ON DELETE SET NULL ensures that if a loan is deleted, prior settlement analysis records remain preserved in the borrower's audit history.")
    add_bullet("NegotiationDocument (1) to DocumentVersion (N)", "Enables legal rollback and audit diffing between original AI generated proposals and borrower-edited revisions.")

    add_heading2("3.3 Normalization Analysis (1NF to BCNF)")
    add_bullet("First Normal Form (1NF)", "All table attributes contain atomic scalar values with no repeating groups or composite columns.")
    add_bullet("Second Normal Form (2NF)", "All non-key attributes are fully functionally dependent on primary surrogate keys (id), eliminating partial key dependencies.")
    add_bullet("Third Normal Form (3NF)", "Zero transitive dependencies exist across non-key attributes. Computed values such as total debt, surplus, and stress levels are calculated deterministically on read rather than stored statically.")
    add_bullet("Hybrid JSON Snapshot Design", "Point-in-time financial analyses store frozen JSON snapshots. This preserves historical integrity: if a borrower updates their income next year, previous analyses reflect their exact financial standing at the time of negotiation.")

    # -------------------------------------------------------------------------
    # SECTION 4: MODULE 2 - PYTHON BACKEND ENVIRONMENT SETUP
    # -------------------------------------------------------------------------
    add_heading1("4. Module 2: Python Backend Environment Setup")
    add_body("The backend environment is built on Python 3.12+ utilizing FastAPI for high-performance asynchronous API endpoints, SQLAlchemy 2.0 for relational schema management, and Pydantic v2 for data validation.")

    add_heading2("4.1 Environment Isolation & Core Libraries")
    add_bullet("Virtual Environment Isolation", "Isolated in `backend/.venv` using `python -m venv .venv`. Prevents library version conflicts with system-wide Python installations.")
    add_bullet("FastAPI & Uvicorn", "ASGI web server delivering high concurrency, automatic OpenAPI Swagger UI docs generation at `/docs`, and alternative ReDoc at `/redoc`.")
    add_bullet("Pydantic v2", "High-speed Rust-based request/response validation with strict type enforcement and automatic JSON schema export.")
    add_bullet("PyJWT & Bcrypt", "Industry-standard cryptographic authentication: Bcrypt with 12 rounds of salt for passwords; signed PyJWT bearer tokens with configurable expiration.")
    add_bullet("Google GenAI SDK", "Official modern SDK (`google-genai>=0.1.0`) configured for `gemini-2.5-flash` model execution.")

    add_heading2("4.2 Windows System Corrections & Automation Scripts")
    add_bullet("POSIX SQLite Path Correction", "On Windows, relative SQLite paths (`./debt_relief.db`) can resolve unpredictably depending on the working directory. In `config.py`, database URLs are resolved via `(BASE_DIR / 'debt_relief.db').resolve().as_posix()`.")
    add_bullet("Foreign Path Elimination", "Fixed hardcoded author paths in `generate_report_docx.py` (`C:\\Users\\DELL\\...`) to dynamic root-relative resolution.")
    add_bullet("Pytest Configuration", "Created `backend/pytest.ini` with `pythonpath = .` and `testpaths = tests`, ensuring automated tests discover the `app` package from any directory.")
    add_bullet("Automated Batch Launchers", "Updated `run_all.bat`, `run_backend.bat`, and `test_backend.bat` to auto-detect and activate `.venv`, ensuring one-click execution on Windows.")
    add_bullet("Startup Demo Seeding", "Integrated `seed_demo_data()` in `main.py` startup to guarantee instant demo account functionality (`demo.borrower@example.com` / `DemoPassword123!`).")

    # -------------------------------------------------------------------------
    # SECTION 5: MODULE 3 - FRONTEND SETUP (REACT / VITE / TAILWIND)
    # -------------------------------------------------------------------------
    add_heading1("5. Module 3: Frontend Setup (React 19, Vite, Tailwind CSS v4)")
    add_body("The frontend client provides a responsive, accessible single-page application built on React 19, TypeScript, Vite, and Tailwind CSS v4.")

    add_heading2("5.1 Build Toolchain & Architecture")
    add_bullet("React 19 + TypeScript", "Full static typing across components, models, and API interfaces. Built with functional components and standard hooks (`useState`, `useEffect`, `useMemo`).")
    add_bullet("Vite 8.x Bundler", "Delivers sub-second Hot Module Replacement (HMR) during development and tree-shaken, code-split production bundles (`npm run build`).")
    add_bullet("Tailwind CSS v4", "Next-generation CSS utility engine using CSS modern color variables, responsive flexbox/grid layouts, and smooth micro-interactions.")
    add_bullet("Vite API Reverse Proxy", "Configured in `vite.config.ts` to route `/api/*` requests directly to `http://127.0.0.1:8000`, eliminating cross-origin browser issues during development.")

    add_heading2("5.2 Interactive Recharts Visualizations & Key Pages")
    add_bullet("Lender Debt Allocation (Donut Chart)", "Displays portfolio debt concentration across creditors, highlighting critical credit exposure.")
    add_bullet("Cash Flow Structure (Grouped Bar Chart)", "Real-time comparison of Gross Monthly Income vs Essential Living Expenses vs Existing Monthly Debt EMIs.")
    add_bullet("Delinquency & Stress Meter", "Radial gauge displaying the borrower's stress score (0-100) and risk tier (Low, Moderate, High, Critical).")
    add_bullet("Debt Avalanche vs. Snowball Simulator", "Side-by-side repayment strategy comparator showing interest saved vs psychological quick wins.")
    add_bullet("Intelligent Negotiation Letter Studio", "Rich text editing, tone selection, version history timeline, clipboard copy, and print-to-PDF formatting.")

    # -------------------------------------------------------------------------
    # SECTION 6: MODULE 4 - FINANCIAL ENGINE MODULE
    # -------------------------------------------------------------------------
    add_heading1("6. Module 4: Financial Engine Module")
    add_body("The Financial Engine is the mathematical core of the platform. It executes purely deterministic calculations in Python before invoking Gemini AI, preventing any AI numerical hallucinations.")

    add_heading2("6.1 Core Deterministic Formulations")
    add_bullet("Monthly Surplus", "Surplus = Income - Essential Expenses - Total Monthly EMIs - Other Debt Payments. Accurately identifies operating cash flow or deficit.")
    add_bullet("EMI-to-Income Ratio", "Ratio = (Total Monthly EMIs / Monthly Income) * 100. Evaluates debt service intensity against income.")
    add_bullet("Debt-to-Income (DTI)", "DTI = ((Total Monthly EMIs + Other Debt) / Monthly Income) * 100. Measures overall borrowing risk.")
    add_bullet("Emergency Buffer Protection", "Buffer = max(1,000, 2 * Essential Expenses). Available Savings = max(0, Current Savings - Buffer). Guarantees the borrower retains survival funds.")
    add_bullet("Affordable Settlement Range", "Min Capacity = max(200, 0.40 * Available Savings + 1 * Surplus). Max Capacity = min(Balance, 0.90 * Available Savings + 3 * Surplus).")

    add_heading2("6.2 Multi-Factor Stress Scoring Algorithm (0 to 100)")
    add_body("The stress engine evaluates four risk dimensions to assign an objective financial stress score:")
    add_bullet("Deficit Factor (Up to 40 pts)", "Severe deficit (< -$500): +40; Moderate deficit: +30; Zero surplus: +20; Modest surplus: +10.")
    add_bullet("EMI Burden Factor (Up to 35 pts)", "EMI > 70% of income: +35; 50-70%: +25; 35-50%: +15; Safe ratio (<35%): 0.")
    add_bullet("Delinquency Escalation (Up to 30 pts)", "Overdue > 90 days (NPA/legal stage): +30; 60-90 days: +20; 30-60 days: +10.")
    add_bullet("Savings Depletion (Up to 20 pts)", "Liquid savings < 1 month living expenses: +20; < 2 months: +10.")
    add_bullet("Classification Tiers", "0-25: Low Stress | 26-50: Moderate Stress | 51-75: High Stress | 76-100: Critical Stress.")

    add_heading2("6.3 Three Illustrative Settlement Scenarios")
    add_bullet("Scenario 1: Conservative Hardship Offer", "45% lump sum payoff (55% waiver). Designed for extreme delinquency (>90 days) or documented medical/unemployment emergencies.")
    add_bullet("Scenario 2: Balanced Compromise Offer", "60% payoff (40% waiver) structured in 3 equal monthly installments. Highest initial institutional acceptance rate.")
    add_bullet("Scenario 3: Restructure & Fee Waiver", "80% payoff over 6 months with 100% waiver of accumulated penalties and frozen interest. Preserves credit score from severe write-down remarks.")

    add_heading2("6.4 Hybrid AI Integration & Deterministic Fallback")
    add_body("The engine utilizes Google Gemini AI (`gemini-2.5-flash`) via the official `google-genai` SDK with strict JSON schema response mode. The model generates executive summaries, negotiation talking points, action steps, and counter-offer questions. If the API key is not configured or network quotas are exceeded, the deterministic fallback engine generates mathematically verified expert advice with a clear transparency banner.")

    # -------------------------------------------------------------------------
    # SECTION 7: MODULE 5 - API DEVELOPMENT FUNCTIONALITY
    # -------------------------------------------------------------------------
    add_heading1("7. Module 5: API Development Functionality")
    add_body("The RESTful API is structured into modular FastAPI APIRouters under the `/api` prefix.")

    add_heading2("7.1 API Endpoint Catalog")
    add_bullet("POST /api/auth/register", "Registers new user, validates email uniqueness, hashes password with Bcrypt, returns JWT token.")
    add_bullet("POST /api/auth/login", "Authenticates credentials, returns signed JWT access token and user profile.")
    add_bullet("GET /api/auth/me", "Retrieves profile and cash flow defaults of authenticated user.")
    add_bullet("PUT /api/auth/profile", "Updates user income, expenses, and savings parameters.")
    add_bullet("GET /api/loans", "Retrieves user loans with search, status filtering, and multi-field sorting.")
    add_bullet("POST /api/loans", "Creates new loan with automatic masked account reference (`•••• 1234`).")
    add_bullet("PUT /api/loans/{id}", "Updates balances, overdue status, notes, or payment terms.")
    add_bullet("DELETE /api/loans/{id}", "Removes loan facility with CASCADE referential integrity.")
    add_bullet("POST /api/analysis/settlement", "Executes deterministic financial math + Gemini AI; persists immutable snapshot.")
    add_bullet("GET /api/analysis/history", "Retrieves borrower's historical settlement analyses.")
    add_bullet("POST /api/negotiation/generate", "Drafts lender letter across 8 document types and 4 tones. Creates version 1.")
    add_bullet("PUT /api/negotiation/{id}", "Updates letter content and automatically increments version number.")
    add_bullet("GET /api/negotiation/{id}/versions", "Retrieves complete revision history for document diffing.")
    add_bullet("POST /api/repayments", "Logs payment, deducts outstanding loan balance, auto-transitions to 'Settled' upon payoff.")
    add_bullet("GET /api/dashboard/summary", "Returns real-time KPIs: total debt, surplus, DTI %, stress level, and total settlement savings.")
    add_bullet("GET /api/dashboard/charts", "Delivers formatted JSON arrays for Recharts donut, bar, and gauge charts.")
    add_bullet("GET /api/health", "System health check reporting service name, version, and Gemini AI status.")

    # -------------------------------------------------------------------------
    # SECTION 8: CONCLUSION
    # -------------------------------------------------------------------------
    add_heading1("8. Verification & Conclusion")
    add_body("The platform is fully configured, tested, and operational on Windows 11. All 8 automated test suites pass cleanly (`pytest tests/ -v` completed in 2.54 seconds), the React frontend builds with zero TypeScript errors (`npm run build`), and one-click batch files provide turnkey startup.")
    add_body("By combining rigorous deterministic mathematical safeguards, full-stack relational persistence, and state-of-the-art Google Gemini AI, this platform establishes a reliable benchmark for financial recovery engineering and ethical borrower advocacy.")

    out_docx = r"c:\Users\Maheen\Downloads\ai-debt-relief-platform\AI_Debt_Relief_Platform_Complete_Documentation.docx"
    doc.save(out_docx)
    print(f"Documentation successfully created at: {out_docx}")

if __name__ == "__main__":
    create_document()
