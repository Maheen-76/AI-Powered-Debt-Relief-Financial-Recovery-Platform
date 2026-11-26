import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Color Palette
    C_BG_DARK = RGBColor(15, 23, 42)       # Slate 900
    C_BG_LIGHT = RGBColor(248, 250, 252)   # Slate 50
    C_CARD_BG = RGBColor(255, 255, 255)    # White
    C_CARD_BORDER = RGBColor(226, 232, 240)# Slate 200
    C_TEAL = RGBColor(13, 148, 136)        # Teal 600
    C_TEAL_LIGHT = RGBColor(240, 253, 250)  # Teal 50
    C_BLUE = RGBColor(2, 132, 199)         # Sky 600
    C_TEXT_DARK = RGBColor(15, 23, 42)     # Slate 900
    C_TEXT_MUTED = RGBColor(100, 116, 139) # Slate 500
    C_TEXT_LIGHT = RGBColor(255, 255, 255) # White
    C_AMBER = RGBColor(217, 119, 6)        # Amber 600
    C_INDIGO = RGBColor(79, 70, 229)       # Indigo 600

    def add_header(slide, title, category="AI DEBT RELIEF PLATFORM"):
        cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(8), Inches(0.4))
        tf = cat_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = category.upper()
        p.font.size = Pt(11)
        p.font.bold = True
        p.font.color.rgb = C_TEAL

        t_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.7), Inches(11.5), Inches(0.8))
        tf_t = t_box.text_frame
        tf_t.word_wrap = True
        p_t = tf_t.paragraphs[0]
        p_t.text = title
        p_t.font.size = Pt(24)
        p_t.font.bold = True
        p_t.font.color.rgb = C_TEXT_DARK

    def add_card(slide, left, top, width, height, title="", title_color=C_TEAL, bg_color=C_CARD_BG, border_color=C_CARD_BORDER):
        shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = bg_color
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1.5)

        if title:
            tb = slide.shapes.add_textbox(left + Inches(0.2), top + Inches(0.15), width - Inches(0.4), Inches(0.5))
            tf = tb.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = title
            p.font.size = Pt(15)
            p.font.bold = True
            p.font.color.rgb = title_color
        return shape

    def add_bullet_item(tf, title, desc, title_size=11, desc_size=10.5, space_after=6, is_first=False):
        p = tf.paragraphs[0] if is_first else tf.add_paragraph()
        p.text = f"- {title}: "
        p.font.bold = True
        p.font.size = Pt(title_size)
        p.font.color.rgb = C_TEXT_DARK
        run = p.add_run()
        run.text = desc
        run.font.bold = False
        run.font.size = Pt(desc_size)
        p.space_after = Pt(space_after)

    # =========================================================================
    # SLIDE 1: Title Slide (Dark Background)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = C_BG_DARK
    bg1.line.fill.background()

    tb = s1.shapes.add_textbox(Inches(1.2), Inches(1.8), Inches(11), Inches(3.8))
    tf = tb.text_frame
    tf.word_wrap = True

    p0 = tf.paragraphs[0]
    p0.text = "FINANCIAL ENGINEERING & RECOVERY PLATFORM"
    p0.font.size = Pt(13)
    p0.font.bold = True
    p0.font.color.rgb = C_TEAL
    p0.space_after = Pt(14)

    p1 = tf.add_paragraph()
    p1.text = "AI Powered Debt Relief &\nFinancial Recovery Platform"
    p1.font.size = Pt(38)
    p1.font.bold = True
    p1.font.color.rgb = C_TEXT_LIGHT
    p1.space_after = Pt(18)

    p2 = tf.add_paragraph()
    p2.text = "Comprehensive System Presentation Covering Architecture, ER Modeling,\nDeterministic Financial Math, FastAPI Engine, React Interface & Real-World Impact"
    p2.font.size = Pt(16)
    p2.font.color.rgb = RGBColor(148, 163, 184)
    p2.space_after = Pt(28)

    p3 = tf.add_paragraph()
    p3.text = "Tech Stack: React 19 + TypeScript + Vite | Python 3.12 + FastAPI + SQLAlchemy | Google Gemini AI"
    p3.font.size = Pt(12)
    p3.font.color.rgb = C_TEAL

    # =========================================================================
    # SLIDE 2: Simple Words Overview & Core Problem
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Executive Overview: The Debt Crisis & Our Solution in Simple Words")

    add_card(s2, Inches(0.8), Inches(1.6), Inches(5.6), Inches(5.2), "The Problem: The Borrower Debt Trap", C_AMBER)
    tb = s2.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(5.2), Inches(4.4))
    tf = tb.text_frame
    tf.word_wrap = True
    bullets_p = [
        ("Information Asymmetry", "Distressed borrowers face aggressive collections without knowing institutional policies, fee waiver mechanisms, or settlement benchmarks."),
        ("Financial Stress & Confusion", "When multiple loans default, borrowers don't know whether to pay small loans first, prioritize high interest, or seek a settlement."),
        ("High Cost of Representation", "Hiring financial attorneys or debt settlement agencies costs thousands in upfront retainer fees, worsening borrower insolvency."),
        ("Harassment & Intimidation", "Collection calls create panic, pushing borrowers into predatory payday loans or forfeiting survival reserves.")
    ]
    for idx, (b_title, b_desc) in enumerate(bullets_p):
        add_bullet_item(tf, b_title, b_desc, 12, 11, 10, is_first=(idx == 0))

    add_card(s2, Inches(6.8), Inches(1.6), Inches(5.7), Inches(5.2), "The Solution: AI-Powered Empowered Advocate", C_TEAL)
    tb2 = s2.shapes.add_textbox(Inches(7.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    bullets_s = [
        ("Deterministic Clarity", "Calculates mathematically exact monthly surplus, debt-to-income (DTI), and a safe emergency buffer so borrowers never surrender essential living cash."),
        ("3 Transparent Scenarios", "Generates Conservative Hardship (45% lump sum), Balanced Compromise (60% 3-pay), and Restructure (80% 6-pay) settlement options."),
        ("Intelligent Letter Drafting", "Generates formal bank-grade hardship and settlement letters across 8 standard banking situations with 4 tone variations."),
        ("Zero-Hallucination Fallback", "Blends Google Gemini AI for personalized negotiation tactics with a 100% reliable deterministic mathematical fallback engine.")
    ]
    for idx, (b_title, b_desc) in enumerate(bullets_s):
        add_bullet_item(tf2, b_title, b_desc, 12, 11, 10, is_first=(idx == 0))

    # =========================================================================
    # SLIDE 3: Overall System Working & Workflow
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Overall System Architecture & End-to-End User Journey")

    steps = [
        ("Step 1: Financial Ingestion", "Borrower inputs monthly income, essential survival expenses, and liquid savings. Full CRUD debt account entry.", C_TEAL),
        ("Step 2: Deterministic Engine", "Python computes DTI, EMI-to-Income, surplus, delinquency penalty tier, and 0-100 Stress Score.", C_BLUE),
        ("Step 3: Scenarios & AI Advice", "Platform structures 3 settlement offers and calls Gemini AI for personalized negotiation scripts.", C_INDIGO),
        ("Step 4: Formal Letter Generation", "Borrower drafts official lender proposals, customizes tone, edits in rich UI, and exports to PDF.", C_AMBER)
    ]
    for idx, (st_t, st_d, st_c) in enumerate(steps):
        left = Inches(0.8 + idx * 2.95)
        add_card(s3, left, Inches(1.6), Inches(2.8), Inches(4.0), st_t, st_c)
        tb = s3.shapes.add_textbox(left + Inches(0.15), Inches(2.3), Inches(2.5), Inches(3.1))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = st_d
        p.font.size = Pt(12)
        p.font.color.rgb = C_TEXT_DARK

    add_card(s3, Inches(0.8), Inches(5.9), Inches(11.7), Inches(1.0), "", C_TEAL, C_TEAL_LIGHT, C_TEAL)
    tb_bot = s3.shapes.add_textbox(Inches(1.0), Inches(5.95), Inches(11.3), Inches(0.9))
    tf_bot = tb_bot.text_frame
    tf_bot.word_wrap = True
    p = tf_bot.paragraphs[0]
    p.text = "Result: Borrowers gain institutional-grade leverage, avoid premature bankruptcy, protect basic survival capital, and establish a verifiable repayment paper trail."
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = C_TEAL

    # =========================================================================
    # SLIDE 4: Module 1 - Design & Analysis of ER Diagram (Part 1: Entities)
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Module 1: Relational Database Architecture & Entity Design", "MODULE 1: ER DIAGRAM & DATA MODEL")

    entities = [
        ("User Entity (users)", [
            "id: Integer (Primary Key)",
            "email: String (Unique, Indexed)",
            "hashed_password: String (Bcrypt)",
            "full_name, phone: String",
            "monthly_income, essential_expenses: Float",
            "current_savings: Float",
            "is_active: Boolean",
            "created_at, updated_at: DateTime"
        ]),
        ("Loan Entity (loans)", [
            "id: Integer (Primary Key)",
            "user_id: FK -> users.id (CASCADE)",
            "lender_name, loan_type: String",
            "account_reference: String",
            "original_amount, outstanding_balance: Float",
            "monthly_emi, interest_rate: Float",
            "overdue_days, missed_installments_amount",
            "status: Active/Overdue/Settled/Closed"
        ]),
        ("RepaymentRecord (repayments)", [
            "id: Integer (Primary Key)",
            "user_id: FK -> users.id (CASCADE)",
            "loan_id: FK -> loans.id (CASCADE)",
            "payment_type: Regular/Settlement/Partial",
            "amount_paid: Float",
            "payment_date, reference_number: String",
            "remaining_balance_after: Float",
            "Maintains audit trail of settlement savings"
        ])
    ]
    for idx, (e_name, fields) in enumerate(entities):
        left = Inches(0.8 + idx * 3.95)
        add_card(s4, left, Inches(1.6), Inches(3.8), Inches(5.2), e_name, C_TEAL)
        tb = s4.shapes.add_textbox(left + Inches(0.15), Inches(2.2), Inches(3.5), Inches(4.4))
        tf = tb.text_frame
        tf.word_wrap = True
        for f_idx, f in enumerate(fields):
            p = tf.paragraphs[0] if f_idx == 0 else tf.add_paragraph()
            p.text = f"- {f}"
            p.font.size = Pt(11)
            p.font.color.rgb = C_TEXT_DARK
            p.space_after = Pt(4)

    # =========================================================================
    # SLIDE 5: Module 1 - ER Relationships, Cardinality & Normalization
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Module 1: ER Cardinality, JSON Snapshots & Normalization Analysis", "MODULE 1: ER DIAGRAM & DATA MODEL")

    add_card(s5, Inches(0.8), Inches(1.6), Inches(5.7), Inches(5.2), "Cardinality & Foreign Key Rules", C_BLUE)
    tb = s5.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf = tb.text_frame
    tf.word_wrap = True
    rel_data = [
        ("User (1) to Loans (N)", "One borrower owns multiple debt accounts. ON DELETE CASCADE ensures user deletion clears all associated obligations."),
        ("User (1) to Repayments (N)", "Maintains user payment ledger. Every payment references both user and specific loan."),
        ("Loan (1) to Settlement Analyses (N)", "ON DELETE SET NULL preserves user's historical mathematical scenarios even if a loan is later deleted."),
        ("Loan (1) to Negotiation Documents (N)", "Letters reference loans. Version table (1:N) tracks revisions with subject/content diffs."),
        ("NegotiationDoc (1) to DocumentVersion (N)", "Provides complete audit rollback to prior drafted versions with timestamps.")
    ]
    for idx, (r_title, r_desc) in enumerate(rel_data):
        add_bullet_item(tf, r_title, r_desc, 11, 10.5, 8, is_first=(idx == 0))

    add_card(s5, Inches(6.8), Inches(1.6), Inches(5.7), Inches(5.2), "Normalization & Immutable Audit Snapshots", C_INDIGO)
    tb2 = s5.shapes.add_textbox(Inches(7.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    norm_data = [
        ("3NF & BCNF Compliance", "Atomic scalar attributes in 1NF; zero partial dependencies on surrogate keys (2NF); zero transitive dependencies across non-key fields (3NF)."),
        ("Hybrid JSON Schema Pattern", "SettlementAnalysis and NegotiationDocument store immutable JSON snapshots (`input_snapshot`, `metrics_snapshot`, `ai_guidance`)."),
        ("Why JSON Snapshots?", "When a borrower updates income next month, previous settlement scenarios remain mathematically immutable for historical legal fidelity."),
        ("Data Integrity Guards", "SQLite index on `email`, `user_id`, `loan_id` guarantees O(log N) retrieval speeds for multi-tenant query isolation.")
    ]
    for idx, (n_title, n_desc) in enumerate(norm_data):
        add_bullet_item(tf2, n_title, n_desc, 11, 10.5, 8, is_first=(idx == 0))

    # =========================================================================
    # SLIDE 6: Module 2 - Python Backend Environment Setup
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Module 2: Python Backend Environment & Modern Framework Setup", "MODULE 2: BACKEND SETUP")

    add_card(s6, Inches(0.8), Inches(1.6), Inches(5.7), Inches(5.2), "Python 3.12+ Runtime & Virtual Isolation", C_TEAL)
    tb = s6.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf = tb.text_frame
    tf.word_wrap = True
    b_bullets = [
        ("Virtual Environment (.venv)", "Isolated sandbox created via `python -m venv .venv`. Prevents host machine dependency collisions with global packages."),
        ("FastAPI (v0.115+)", "High-performance asynchronous ASGI framework. Generates automatic OpenAPI/Swagger UI docs and guarantees type-safe request parsing."),
        ("SQLAlchemy 2.0 ORM", "Next-generation declarative mapping with scoped sessions, eager/lazy loading, and strict thread safety (`connect_args={'check_same_thread': False}`)."),
        ("Pydantic v2", "High-speed Rust-powered schema validation (`model_config = ConfigDict(from_attributes=True)`). Strict runtime serialization of floats and dates."),
        ("Security Stack", "Bcrypt password hashing (12 salt rounds) + PyJWT signed bearer tokens with configurable expiry (default 1,440 mins).")
    ]
    for idx, (b_title, b_desc) in enumerate(b_bullets):
        add_bullet_item(tf, b_title, b_desc, 11, 10.5, 8, is_first=(idx == 0))

    add_card(s6, Inches(6.8), Inches(1.6), Inches(5.7), Inches(5.2), "Directory Layout & System Components", C_BLUE)
    tb2 = s6.shapes.add_textbox(Inches(7.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    layout_data = [
        ("backend/app/main.py", "ASGI application initialization, CORS middleware, router registration, auto-schema creation, and demo data startup seeding."),
        ("backend/app/config.py", "Centralized Settings class with `.env` loader and cross-platform POSIX path resolver."),
        ("backend/app/database.py", "Engine factory, sessionmaker, and `get_db` dependency generator for FastAPI request lifecycles."),
        ("backend/app/services/", "Modular domain logic: `financial_calc.py`, `gemini_service.py`, `letter_templates.py`, and `seed_data.py`."),
        ("backend/app/routers/", "Dedicated route controllers for `auth`, `loans`, `analysis`, `negotiation`, `repayments`, and `dashboard`.")
    ]
    for idx, (l_title, l_desc) in enumerate(layout_data):
        add_bullet_item(tf2, l_title, l_desc, 11, 10.5, 8, is_first=(idx == 0))

    # =========================================================================
    # SLIDE 7: Module 2 - Windows Environment Configuration & Automation
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Module 2: Windows System Corrections & One-Click Launchers", "MODULE 2: BACKEND SETUP")

    add_card(s7, Inches(0.8), Inches(1.6), Inches(5.7), Inches(5.2), "Key System Corrections Made", C_AMBER)
    tb = s7.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf = tb.text_frame
    tf.word_wrap = True
    c_bullets = [
        ("Eliminated Foreign Hardcoded Paths", "Fixed `generate_report_docx.py` which was hardcoded to `C:\\Users\\DELL\\...`. Converted to dynamic `Path(__file__).parent` resolution."),
        ("POSIX SQLite Path Resolution", "On Windows, relative SQLite URIs (`./debt_relief.db`) fail depending on cwd. Fixed in `config.py` using `(BASE_DIR / 'debt_relief.db').resolve().as_posix()`."),
        ("Pytest Rootdir Auto-Discovery", "Added `backend/pytest.ini` with `pythonpath = .` and `testpaths = tests`, ensuring test suite runs from root or batch files without import errors."),
        ("Automated Demo Account Seeding", "Integrated `seed_demo_data()` into `main.py` startup, ensuring immediate out-of-the-box demo login with 4 loans and sample records.")
    ]
    for idx, (c_title, c_desc) in enumerate(c_bullets):
        add_bullet_item(tf, c_title, c_desc, 11, 10.5, 8, is_first=(idx == 0))

    add_card(s7, Inches(6.8), Inches(1.6), Inches(5.7), Inches(5.2), "Automated Batch Launchers", C_TEAL)
    tb2 = s7.shapes.add_textbox(Inches(7.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    bat_bullets = [
        ("run_all.bat", "One-click launcher that opens two separate cmd windows for Backend API (port 8000) and Frontend Client (port 5173). Auto-activates `.venv`."),
        ("run_backend.bat", "Starts Uvicorn server on `127.0.0.1:8000` with hot-reload enabled. Activates `.venv\\Scripts\\activate.bat` automatically."),
        ("run_frontend.bat", "Executes `npm run dev` in the frontend directory to start the Vite HMR development server."),
        ("test_backend.bat", "Runs complete Pytest suite (`pytest tests/ -v`), executing 8 integration and unit test suites across all endpoints in ~2.5 seconds.")
    ]
    for idx, (b_title, b_desc) in enumerate(bat_bullets):
        add_bullet_item(tf2, b_title, b_desc, 11, 10.5, 8, is_first=(idx == 0))

    # =========================================================================
    # SLIDE 8: Module 3 - Frontend Setup: Modern React & Vite Stack
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "Module 3: Frontend Toolchain (React 19, Vite, TypeScript)", "MODULE 3: FRONTEND SETUP")

    add_card(s8, Inches(0.8), Inches(1.6), Inches(5.7), Inches(5.2), "Modern React & Build Stack", C_BLUE)
    tb = s8.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf = tb.text_frame
    tf.word_wrap = True
    f_bullets = [
        ("React 19 Core", "Utilizes modern functional components, standard hooks (`useState`, `useEffect`, `useMemo`, `useCallback`), and strict immutability."),
        ("TypeScript 5.x", "End-to-end interface definitions for loans, financial metrics, scenarios, and user sessions. Zero compile errors on `npm run build`."),
        ("Vite 8.x Next-Gen Bundler", "Lightning-fast sub-second Hot Module Replacement (HMR) and optimized Rollup/Rolldown production chunking."),
        ("Tailwind CSS v4", "High-performance CSS engine with modern theme variables, responsive design grid, accessible color contrasts, and subtle elevation shadows.")
    ]
    for idx, (f_title, f_desc) in enumerate(f_bullets):
        add_bullet_item(tf, f_title, f_desc, 11, 10.5, 10, is_first=(idx == 0))

    add_card(s8, Inches(6.8), Inches(1.6), Inches(5.7), Inches(5.2), "Client Libraries & Proxy Configuration", C_INDIGO)
    tb2 = s8.shapes.add_textbox(Inches(7.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    lib_bullets = [
        ("Vite Dev Server Proxy", "Configured in `vite.config.ts` to redirect `/api` calls directly to `http://127.0.0.1:8000`, eliminating local CORS friction."),
        ("Axios HTTP Client", "Centralized API client with automatic JWT token attachment in `Authorization: Bearer <token>` request interceptors."),
        ("React Router v7", "Declarative client-side routing with `ProtectedRoute` wrapper guarding `/dashboard`, `/loans`, `/advisor`, `/letters`, and `/profile`."),
        ("Lucide React Icons", "Clean SVG iconography for financial metrics, risk warning pills, status badges, and action triggers.")
    ]
    for idx, (l_title, l_desc) in enumerate(lib_bullets):
        add_bullet_item(tf2, l_title, l_desc, 11, 10.5, 10, is_first=(idx == 0))

    # =========================================================================
    # SLIDE 9: Module 3 - UI/UX Architecture & Data Visualizations
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "Module 3: UI Architecture, Recharts Analytics & User Experience", "MODULE 3: FRONTEND SETUP")

    add_card(s9, Inches(0.8), Inches(1.6), Inches(5.7), Inches(5.2), "Interactive Recharts Visualizations", C_TEAL)
    tb = s9.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf = tb.text_frame
    tf.word_wrap = True
    v_bullets = [
        ("Lender Debt Allocation (Donut)", "Visualizes portfolio concentration across creditors, highlighting which lenders hold the majority of risk."),
        ("Cash Flow Structure (Grouped Bar)", "Compares Gross Monthly Income vs Essential Living Expenses vs Existing Monthly Debt EMIs in real time."),
        ("Delinquency & Stress Meter", "Radial gauge reflecting the borrower's stress tier (Low, Moderate, High, Critical) with dynamic warning badges."),
        ("Strategic Repayment Comparator", "Live side-by-side simulator comparing Debt Avalanche (minimizing total interest) vs Debt Snowball (fast psychological momentum).")
    ]
    for idx, (v_title, v_desc) in enumerate(v_bullets):
        add_bullet_item(tf, v_title, v_desc, 11, 10.5, 8, is_first=(idx == 0))

    add_card(s9, Inches(6.8), Inches(1.6), Inches(5.7), Inches(5.2), "Key Interface Pages & Features", C_AMBER)
    tb2 = s9.shapes.add_textbox(Inches(7.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    p_bullets = [
        ("Executive Dashboard", "Live KPI cards: Total Debt, Monthly Surplus, DTI %, Overdue Accounts, and Recorded Settlement Savings counter."),
        ("Loan Facility Manager", "Full CRUD table with status filtering, multi-column sorting, masked account numbers (`•••• 1234`), and record repayment modal."),
        ("Settlement Advisor Workspace", "Interactive scenario calculator comparing 3 settlement offers with feasibility ratings, pros/cons, and AI strategy plan."),
        ("Intelligent Letter Studio", "Rich letter editor, tone switcher (Formal/Polite/Concise/Empathetic), version history, clipboard copy, and print/PDF formatting.")
    ]
    for idx, (p_title, p_desc) in enumerate(p_bullets):
        add_bullet_item(tf2, p_title, p_desc, 11, 10.5, 8, is_first=(idx == 0))

    # =========================================================================
    # SLIDE 10: Module 4 - Financial Engine Module: Deterministic Math
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "Module 4: Deterministic Financial Mathematics Engine", "MODULE 4: FINANCIAL ENGINE")

    formulas = [
        ("1. Monthly Surplus Calculation", "Surplus = Income - Essential Expenses - Sum(EMI) - Other Recurring Debts\nIndicates whether the household is operating in a surplus or acute monthly deficit.", C_TEAL),
        ("2. EMI & Debt-to-Income (DTI) Ratios", "EMI-to-Income = (Total Monthly EMIs / Monthly Income) * 100\nDTI = ((Total EMIs + Other Debt) / Monthly Income) * 100\nZero-safe: returns 0% if income <= 0 and obligations == 0.", C_BLUE),
        ("3. Emergency Buffer Protection", "Buffer = max(1,000, 2 * Essential Expenses)\nAvailable Savings = max(0, Current Savings - Buffer)\nGuarantees borrower never empties survival funds into a bank settlement.", C_AMBER),
        ("4. Affordable Settlement Capacity", "Min Settlement = max(200, 0.40 * Available Savings + 1 * Surplus)\nMax Settlement = min(Balance, 0.90 * Available Savings + 3 * Surplus)\nEstablishes mathematically grounded boundary parameters.", C_INDIGO)
    ]
    for idx, (f_name, f_desc, f_color) in enumerate(formulas):
        col = idx % 2
        row = idx // 2
        left = Inches(0.8 + col * 5.95)
        top = Inches(1.6 + row * 2.7)
        add_card(s10, left, top, Inches(5.7), Inches(2.4), f_name, f_color)
        tb = s10.shapes.add_textbox(left + Inches(0.15), top + Inches(0.55), Inches(5.3), Inches(1.7))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = f_desc
        p.font.size = Pt(11)
        p.font.color.rgb = C_TEXT_DARK

    # =========================================================================
    # SLIDE 11: Module 4 - Multi-Factor Stress Scoring & 3 Scenarios
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "Module 4: Multi-Factor Stress Scoring & 3 Settlement Scenarios", "MODULE 4: FINANCIAL ENGINE")

    add_card(s11, Inches(0.8), Inches(1.6), Inches(5.7), Inches(5.2), "Multi-Factor Stress Scoring (0 - 100)", C_AMBER)
    tb = s11.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf = tb.text_frame
    tf.word_wrap = True
    sc_bullets = [
        ("Deficit Score (Up to +40 pts)", "Severe deficit (< -$500): +40 pts; Moderate deficit: +30 pts; Zero surplus: +20 pts; Modest surplus: +10 pts."),
        ("EMI Burden Score (Up to +35 pts)", "EMI > 70% of income: +35 pts; 50-70%: +25 pts; 35-50%: +15 pts; Safe ratio (<35%): 0 pts."),
        ("Delinquency Escalation (Up to +30 pts)", "Overdue > 90 days (NPA/legal risk): +30 pts; 60-90 days: +20 pts; 30-60 days: +10 pts."),
        ("Savings Vulnerability (Up to +20 pts)", "Liquid savings < 1 month expenses: +20 pts; < 2 months: +10 pts."),
        ("Final Classification", "0-25: Low | 26-50: Moderate | 51-75: High | 76-100: Critical.")
    ]
    for idx, (s_title, s_desc) in enumerate(sc_bullets):
        add_bullet_item(tf, s_title, s_desc, 11, 10.5, 6, is_first=(idx == 0))

    add_card(s11, Inches(6.8), Inches(1.6), Inches(5.7), Inches(5.2), "3 Algorithmic Settlement Scenarios", C_TEAL)
    tb2 = s11.shapes.add_textbox(Inches(7.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    scen_bullets = [
        ("Scenario 1: Conservative Hardship Offer", "Offer 45% lump sum (55% waiver). Designed for extreme delinquency (>90 days) or acute medical/job-loss hardship."),
        ("Scenario 2: Balanced Compromise Offer", "Offer 60% of balance (40% waiver) divided across 3 monthly installments. Highest bank acceptance rate."),
        ("Scenario 3: Restructure & Fee Waiver", "Offer 80% payoff over 6 months with 100% freeze on late penalties and compounding interest. Protects credit rating."),
        ("Consumer Protection Guardrails", "Every scenario evaluates feasibility rating against surplus: Easy, Moderate, or Stretched. Insists on written bank agreement before payment.")
    ]
    for idx, (s_title, s_desc) in enumerate(scen_bullets):
        add_bullet_item(tf2, s_title, s_desc, 11, 10.5, 8, is_first=(idx == 0))

    # =========================================================================
    # SLIDE 12: Module 4 - Hybrid AI Engine: Gemini + Deterministic Fallback
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "Module 4: Hybrid AI Architecture: Google Gemini + Fallback", "MODULE 4: FINANCIAL ENGINE")

    add_card(s12, Inches(0.8), Inches(1.6), Inches(5.7), Inches(5.2), "Google Gemini AI Integration", C_INDIGO)
    tb = s12.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf = tb.text_frame
    tf.word_wrap = True
    ai_bullets = [
        ("Modern google-genai SDK", "Employs the official modern Google GenAI Python SDK (`from google import genai`) with `gemini-2.5-flash` model configuration."),
        ("Strict JSON Schema Mode", "Forces Gemini to return structured, typed JSON schema including executive summary, action plans, talking points, and lender counter-questions."),
        ("Zero Arithmetic Delegation", "Numbers are never calculated by the LLM. All financial math, percentages, and surplus figures are pre-computed in Python and passed as ground truth."),
        ("Contextual Negotiation Scripts", "Adapts talking points to borrower's exact verified delinquency days, medical hardship reasons, and available cash limits.")
    ]
    for idx, (a_title, a_desc) in enumerate(ai_bullets):
        add_bullet_item(tf, a_title, a_desc, 11, 10.5, 8, is_first=(idx == 0))

    add_card(s12, Inches(6.8), Inches(1.6), Inches(5.7), Inches(5.2), "Deterministic Fallback & Ethics Engine", C_TEAL)
    tb2 = s12.shapes.add_textbox(Inches(7.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    fb_bullets = [
        ("Guaranteed Uptime", "If `GEMINI_API_KEY` is unset, invalid, or hits rate limits, the platform seamlessly switches to deterministic expert rule generation."),
        ("Transparency Flag", "API response clearly returns `is_ai_generated: false` with an explanatory disclaimer banner displayed in the user interface."),
        ("Rule-Based Intelligence", "Fallback engine incorporates verified credit counseling heuristics for each stress level (Critical, High, Moderate, Low)."),
        ("Compliance Disclaimers", "Automatic financial & legal disclaimer stating that generated advice does not constitute formal legal or credit bureau advice.")
    ]
    for idx, (f_title, f_desc) in enumerate(fb_bullets):
        add_bullet_item(tf2, f_title, f_desc, 11, 10.5, 8, is_first=(idx == 0))

    # =========================================================================
    # SLIDE 13: Module 5 - API Development: Routers & Authentication
    # =========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    add_header(s13, "Module 5: API Architecture, Authentication & Loan CRUD Endpoints", "MODULE 5: API DEVELOPMENT")

    add_card(s13, Inches(0.8), Inches(1.6), Inches(5.7), Inches(5.2), "Authentication & User Management (/api/auth)", C_BLUE)
    tb = s13.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf = tb.text_frame
    tf.word_wrap = True
    api_auth = [
        ("POST /api/auth/register", "Validates input via Pydantic, checks email uniqueness, hashes password with Bcrypt, returns JWT access token."),
        ("POST /api/auth/login", "Authenticates email/password, checks account active flag, returns signed JWT token and user profile."),
        ("GET /api/auth/me", "FastAPI dependency `get_current_user` extracts Bearer token from header, validates sub claim, returns current profile."),
        ("PUT /api/auth/profile", "Updates user financial defaults: monthly income, essential survival expenses, and liquid savings."),
        ("PUT /api/auth/change-password", "Validates old password before hashing and persisting the new credential.")
    ]
    for idx, (a_title, a_desc) in enumerate(api_auth):
        add_bullet_item(tf, a_title, a_desc, 11, 10, 6, is_first=(idx == 0))

    add_card(s13, Inches(6.8), Inches(1.6), Inches(5.7), Inches(5.2), "Loan Management Endpoints (/api/loans)", C_TEAL)
    tb2 = s13.shapes.add_textbox(Inches(7.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    api_loans = [
        ("GET /api/loans", "Retrieves all user loans with filtering (`search`, `status`, `loan_type`) and sorting (`outstanding_balance`, `overdue_days`, `asc/desc`)."),
        ("POST /api/loans", "Creates new loan record bound to authenticated `user_id`. Computes initial masked account reference (`•••• 1234`)."),
        ("GET /api/loans/{id}", "Retrieves loan details with multi-tenant ownership check (`user_id == current_user.id`)."),
        ("PUT /api/loans/{id}", "Updates balances, EMI, interest rate, notes, or delinquency status (`Overdue`, `Settled`, `Closed`)."),
        ("DELETE /api/loans/{id}", "Deletes loan; triggers cascading cleanup or preserves audit snapshots via SET NULL.")
    ]
    for idx, (l_title, l_desc) in enumerate(api_loans):
        add_bullet_item(tf2, l_title, l_desc, 11, 10, 6, is_first=(idx == 0))

    # =========================================================================
    # SLIDE 14: Module 5 - Negotiation, Repayments & Analytics APIs
    # =========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    add_header(s14, "Module 5: Negotiation Letters, Repayments & Dashboard Endpoints", "MODULE 5: API DEVELOPMENT")

    add_card(s14, Inches(0.8), Inches(1.6), Inches(5.7), Inches(5.2), "Negotiation & Advisor APIs", C_INDIGO)
    tb = s14.shapes.add_textbox(Inches(1.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf = tb.text_frame
    tf.word_wrap = True
    n_apis = [
        ("POST /api/analysis/settlement", "Executes deterministic financial calculations, retrieves Gemini AI advice, persists immutable historical snapshot."),
        ("GET /api/analysis/history", "Lists borrower's prior financial analyses and stress trajectory."),
        ("POST /api/negotiation/generate", "Generates custom lender letter across 8 document types & 4 tones. Creates initial Version 1 snapshot."),
        ("PUT /api/negotiation/{id}", "Saves borrower edits into a new `DocumentVersion` with automated version incrementing (`v1 -> v2`)."),
        ("GET /api/negotiation/{id}/versions", "Retrieves complete revision history for document diffing and legal rollback.")
    ]
    for idx, (n_title, n_desc) in enumerate(n_apis):
        add_bullet_item(tf, n_title, n_desc, 11, 10, 6, is_first=(idx == 0))

    add_card(s14, Inches(6.8), Inches(1.6), Inches(5.7), Inches(5.2), "Repayments & Dashboard Analytics", C_AMBER)
    tb2 = s14.shapes.add_textbox(Inches(7.0), Inches(2.2), Inches(5.3), Inches(4.4))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    r_apis = [
        ("POST /api/repayments", "Logs EMI or settlement payment. Automatically deducts amount from loan's `outstanding_balance`."),
        ("Auto-Status Transition", "If `outstanding_balance <= 0` upon payment, loan status transitions automatically to `Settled`."),
        ("GET /api/dashboard/summary", "Calculates live aggregates: total debt, monthly surplus, DTI %, stress score, and recorded settlement savings."),
        ("GET /api/dashboard/charts", "Serves structured JSON for Recharts: lender concentration, EMI breakdowns, and income vs essential obligations."),
        ("GET /api/health", "System health check reporting service name, version, and Gemini AI status.")
    ]
    for idx, (r_title, r_desc) in enumerate(r_apis):
        add_bullet_item(tf2, r_title, r_desc, 11, 10, 6, is_first=(idx == 0))

    # =========================================================================
    # SLIDE 15: Real-Time Applications & Practical Industry Impact
    # =========================================================================
    s15 = prs.slides.add_slide(blank_layout)
    add_header(s15, "Real-Time Industry Applications & Socio-Economic Impact", "REAL-WORLD APPLICATIONS")

    apps = [
        ("FinTech Debt Relief Platforms", "Consumer fintech applications can integrate this engine to offer automated debt restructuring, micro-settlement negotiation, and debt payoff planning.", C_TEAL),
        ("Credit Counseling & Non-Profits", "Non-profit financial counseling agencies can use the platform to conduct instant client intake, evaluate stress levels, and generate audit-ready settlement proposals.", C_BLUE),
        ("Banking Loss Mitigation Portals", "Lenders can embed the scenario engine in customer hardship portals to allow distressed borrowers to self-select viable repayment plans before default.", C_INDIGO),
        ("Legal Aid & Borrower Defense", "Community legal clinics can generate professional formal hardship letters and document itemization requests without expensive legal drafting overhead.", C_AMBER)
    ]
    for idx, (a_title, a_desc, a_color) in enumerate(apps):
        col = idx % 2
        row = idx // 2
        left = Inches(0.8 + col * 5.95)
        top = Inches(1.6 + row * 2.7)
        add_card(s15, left, top, Inches(5.7), Inches(2.4), a_title, a_color)
        tb = s15.shapes.add_textbox(left + Inches(0.15), top + Inches(0.55), Inches(5.3), Inches(1.7))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = a_desc
        p.font.size = Pt(11)
        p.font.color.rgb = C_TEXT_DARK

    # =========================================================================
    # SLIDE 16: Summary & Conclusion
    # =========================================================================
    s16 = prs.slides.add_slide(blank_layout)
    bg16 = s16.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg16.fill.solid()
    bg16.fill.fore_color.rgb = C_BG_DARK
    bg16.line.fill.background()

    tb = s16.shapes.add_textbox(Inches(1.2), Inches(1.2), Inches(11), Inches(5.2))
    tf = tb.text_frame
    tf.word_wrap = True

    p0 = tf.paragraphs[0]
    p0.text = "CONCLUSION & PLATFORM HIGHLIGHTS"
    p0.font.size = Pt(13)
    p0.font.bold = True
    p0.font.color.rgb = C_TEAL
    p0.space_after = Pt(14)

    p1 = tf.add_paragraph()
    p1.text = "A Production-Ready Financial Recovery Architecture"
    p1.font.size = Pt(32)
    p1.font.bold = True
    p1.font.color.rgb = C_TEXT_LIGHT
    p1.space_after = Pt(20)

    highlights = [
        "1. Complete Full-Stack Cohesion: React 19 frontend seamlessly coupled with FastAPI asynchronous backend and SQLite ORM.",
        "2. Deterministic Integrity: Zero mathematical hallucination; AI advises while pure Python calculates surplus, DTI, and buffers.",
        "3. Consumer Safeguards: Built-in emergency fund protections prevent borrowers from liquidating survival reserves.",
        "4. Resilient Hybrid AI: Official modern Google GenAI SDK integration with 100% reliable rule-based fallback.",
        "5. Automated Deployment: One-click batch startup scripts, POSIX SQLite path normalization, and automated demo database seeding."
    ]
    for h in highlights:
        p = tf.add_paragraph()
        p.text = h
        p.font.size = Pt(14)
        p.font.color.rgb = RGBColor(226, 232, 240)
        p.space_after = Pt(10)

    out_path = r"c:\Users\Maheen\Downloads\ai-debt-relief-platform\AI_Debt_Relief_Platform_Presentation.pptx"
    prs.save(out_path)
    print(f"Presentation successfully created at: {out_path}")

if __name__ == "__main__":
    create_deck()
