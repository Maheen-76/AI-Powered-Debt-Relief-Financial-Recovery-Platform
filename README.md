# AI Powered Debt Relief & Financial Recovery Platform

A secure, responsive, full-stack financial recovery platform engineered to empower distressed borrowers in understanding their debt portfolio, evaluating sustainable repayment and settlement scenarios, preparing professional lender negotiation requests, and tracking long-term financial recovery.

---

## 1. Key Platform Scenarios & Features

1. **AI-Powered Settlement Recommendation (Scenario 1)**:
   - Evaluates current debt, gross monthly income, essential expenses, existing debt EMIs, and liquid savings.
   - Computes **deterministic metrics in Python** (Monthly Surplus, EMI-to-Income ratio, DTI, protected emergency buffer, and affordable settlement range).
   - Classifies borrower financial stress into **Low, Moderate, High, or Critical** tiers with transparent factor breakdowns.
   - Generates **3 Illustrative Settlement Scenarios**:
     1. *Conservative Hardship Offer* (Aggressive discount for deep delinquency / extreme hardship)
     2. *Balanced Compromise Offer* (Highest acceptance rate; 3-installment structured plan)
     3. *Restructure & Fee Waiver Offer* (Preserves credit history while freezing interest and late fees)
   - Integrates **Google Gemini AI** (official `google-genai` SDK) for personalized guidance, talking points, action plans, and lender questions.
   - Includes a **deterministic fallback engine** when API keys are unconfigured or when network limits are encountered.

2. **Intelligent Negotiation Letter Generation (Scenario 2)**:
   - Generates lender-specific correspondence across **8 distinct document types**:
     1. Settlement Request Letter (One-Time Lump Sum Offer)
     2. EMI Reduction Request
     3. Request for Revised Repayment Schedule
     4. Temporary Financial Hardship Request (Moratorium)
     5. Request for Additional Time to Repay
     6. Request for Official Written Settlement Proposal
     7. Request for Account Statement & Itemized Balance Breakdown
     8. Request to Discuss Available Hardship Arrangements
   - Supports **4 distinct communication tones**: *Formal*, *Polite*, *Concise*, *Empathetic*.
   - Built-in **rich editor**: live edits, clipboard copying, `.txt` download, and formatted `.pdf` printing (`window.print()`).
   - Version history management: save multiple revisions and revert seamlessly.
   - **Pre-Sending Compliance Checklist**: guarantees borrower verifies account numbers, checks affordability, and insists on a signed written agreement on official bank letterhead before paying.

3. **Financial Health Diagnostics & Loan Management (Scenario 3)**:
   - Full CRUD management of debt accounts (Lender, Category, Masked Account Number `•••• 1234`, Outstanding Balance, Monthly EMI, Interest Rate, Days Overdue, Missed Installments).
   - Real-time interactive charts powered by **Recharts**:
     - *Debt Allocation by Lender* (Donut chart)
     - *Cash Flow Structure: Income vs Living Essentials vs Debt Obligations* (Grouped bar chart)
     - *Delinquency & Stress Meter*
   - Strategic Repayment Comparator: **Debt Avalanche** (minimizing interest) vs **Debt Snowball** (quick psychological momentum).
   - Audit trail of verified payments and settlements with automatic loan balance reduction.

---

## 2. Technology Stack

- **Frontend**: React 19, TypeScript, Vite, Tailwind CSS v4, Lucide React icons, Recharts, Axios, React Router v7.
- **Backend**: Python 3.14, FastAPI, SQLAlchemy 2.1 ORM, Pydantic v2, PyJWT, Bcrypt, SQLite.
- **AI Engine**: Official `google-genai` SDK with configurable model (`gemini-2.5-flash` or `gemini-1.5-flash`) + Deterministic Fallback Engine.

---

## 3. Windows Setup & Installation Instructions

### Step 1: Prerequisites
- Windows 10 or 11
- Python 3.10+ (Installed and added to PATH)
- Node.js v18+ and npm v9+ (Installed and added to PATH)

Verify installations in PowerShell or Command Prompt:
```powershell
python --version
pip --version
node --version
npm --version
```

---

### Step 2: Backend Setup & Dependency Installation
Navigate to the `backend` folder:
```powershell
cd backend
```

Install backend requirements:
```powershell
pip install -r requirements.txt
```

---

### Step 3: Environment Configuration (.env)
Copy the example environment configuration:
```powershell
copy .env.example .env
```

Open `.env` in VS Code or Notepad:
```env
# Database connection URL (defaults to SQLite in backend directory)
DATABASE_URL=sqlite:///./debt_relief.db

# JWT Secret for access token signing
SECRET_KEY=local-dev-debt-relief-jwt-secret-key-32-chars-long

# Access token expiry in minutes (1440 minutes = 24 hours)
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# Google Gemini API Key (Obtain free from https://aistudio.google.com/)
# Optional: If left blank, platform automatically runs the deterministic expert engine
GEMINI_API_KEY=your_gemini_api_key_here

# Configurable Gemini Model
GEMINI_MODEL=gemini-2.5-flash
```

---

### Step 4: Frontend Dependency Installation
Open a new terminal window, navigate to the `frontend` folder, and install npm packages:
```powershell
cd frontend
npm install
```

---

### Step 5: Database Initialization
The SQLite database tables initialize automatically on startup using SQLAlchemy declarative schema mapping (`Base.metadata.create_all(bind=engine)`). Existing records are safely preserved across application restarts.

---

## 4. How to Start the Application

### Option A: One-Click Startup (Recommended)
Double-click `run_all.bat` in the root folder, or run:
```powershell
.\run_all.bat
```
This automatically launches both the backend API server and frontend development server in separate windows.

### Option B: Manual Startup

**Terminal 1 (Backend API):**
```powershell
cd backend
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

**Terminal 2 (Frontend Client):**
```powershell
cd frontend
npm run dev
```

---

## 5. Local Application URLs

- **Frontend Application UI**: [http://localhost:5173](http://localhost:5173)
- **FastAPI Interactive Swagger UI Docs**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
- **FastAPI Alternative ReDoc**: [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)
- **Backend Health Check**: [http://127.0.0.1:8000/api/health](http://127.0.0.1:8000/api/health)

---

## 6. How to Run Automated Tests

To run the complete backend test suite (8 comprehensive integration & unit test suites):
```powershell
cd backend
python -m pytest tests/ -v
```
Or double-click `test_backend.bat`.

To verify the frontend TypeScript and production build:
```powershell
cd frontend
npm run build
```

---

## 7. Common Errors and Fixes

1. **`ModuleNotFoundError: No module named 'email_validator'`**:
   - Run `pip install email-validator` in your Python environment.
2. **`ModuleNotFoundError: No module named 'google.genai'`**:
   - Run `pip install google-genai` to install the official modern Google GenAI SDK.
3. **`Port 8000 already in use`**:
   - Terminate the lingering process or run uvicorn on another port: `uvicorn app.main:app --port 8001`.
4. **Vite shows network error connecting to `/api`**:
   - Ensure the backend FastAPI server is running on `http://127.0.0.1:8000`. The Vite server automatically proxies `/api` requests to port 8000.
5. **Gemini API Key missing or quota exceeded**:
   - The platform will not crash! It will automatically switch to the deterministic expert fallback engine and flag `is_ai_generated: false` with a clear explanation banner.

---

## 8. Instant Demo Account

On the `/login` screen, click the **"Instant Demo Account Sign-In"** button to automatically log in as a pre-populated borrower (`demo.borrower@example.com` / `DemoPassword123!`) with sample loan facilities, cash flow numbers, and analytics ready for immediate demonstration.
