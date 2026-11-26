import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from pathlib import Path

doc = docx.Document()

# Page Margins
sections = doc.sections
for section in sections:
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.25)
    section.right_margin = Inches(1.0)

def add_title(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.name = 'Arial'
    run.font.size = Pt(18)
    run.font.bold = True
    run.font.color.rgb = RGBColor(15, 23, 42)
    return p

def add_subtitle(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.font.name = 'Arial'
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = RGBColor(13, 148, 136)
    return p

def add_heading1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(6)
    run = p.add_run(text)
    run.font.name = 'Arial'
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = RGBColor(15, 23, 42)
    return p

def add_heading2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text)
    run.font.name = 'Arial'
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.color.rgb = RGBColor(13, 148, 136)
    return p

def add_body(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(51, 65, 85)
    return p

def add_bullet(text):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    run.font.name = 'Calibri'
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(51, 65, 85)
    return p

# COVER PAGE
add_title("A COMPREHENSIVE INTERNSHIP REPORT\nON\nGOOGLE CLOUD GENERATIVE AI")
add_subtitle("In partial fulfillment of the requirements for the award of the degree of\nBACHELOR OF TECHNOLOGY\nIN\nCOMPUTER SCIENCE AND ENGINEERING")

p_cand = doc.add_paragraph()
p_cand.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_cand.paragraph_format.space_before = Pt(20)
r = p_cand.add_run("Submitted by:\nSRI CHARAN PERIKALA\nHall Ticket No.: 24765A0523\n")
r.font.bold = True
r.font.size = Pt(12)

p_inst = doc.add_paragraph()
p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_inst.paragraph_format.space_before = Pt(20)
r2 = p_inst.add_run("Department of Computer Science and Engineering\nLAKIREDDY BALI REDDY COLLEGE OF ENGINEERING (AUTONOMOUS)\n(Affiliated to JNTU Kakinada, Approved by AICTE, Accredited by NAAC & NBA)\nMylavaram – 521230, Krishna District, Andhra Pradesh\n\nIn Collaboration with:\nSmartBridge Educational Services Pvt. Ltd. (MySkillWallet / SmartInternz)\nAndhra Pradesh State Council of Higher Education (APSCHE)\nSupported by Google for Developers\nJuly 2026")
r2.font.size = Pt(11)

doc.add_page_break()

# CERTIFICATE
add_heading1("CERTIFICATE OF INTERNSHIP COMPLETION")
add_body("This is to certify that Mr. Sri Charan Perikala, bearing Hall Ticket No. 24765A0523, a student of B.Tech in Computer Science and Engineering at Lakireddy Bali Reddy College of Engineering (Affiliated to JNTU Kakinada), has successfully completed the Short-Term Virtual Internship Program of 2 Months (120 Hours) in Google Cloud Generative AI organized by SmartBridge Educational Services Pvt. Ltd. in collaboration with the Andhra Pradesh State Council of Higher Education (APSCHE) and supported by Google for Developers.")
add_bullet("Certificate ID: VIP-GENAI-2026-0252")
add_bullet("Date of Completion: July 27, 2026")
add_bullet("Mode: Virtual / Industry-Led Experiential Learning")
add_bullet("Capstone Project Developed: AI Powered Debt Relief & Financial Recovery Platform")

# ACKNOWLEDGEMENT
add_heading1("ACKNOWLEDGEMENTS")
add_body("First and foremost, I express my sincere gratitude to the Andhra Pradesh State Council of Higher Education (APSCHE) for providing this enriching platform and fostering industry-aligned technical competence among engineering students across the state.")
add_body("I extend my heartfelt thanks to SmartBridge Educational Services Pvt. Ltd., Founder & CEO Amarendar Katkam, and Google for Developers for organizing the Google Cloud Generative AI Virtual Internship. The structured curriculum on the MySkillWallet platform, the immersive Google Cloud Skills Boost labs, and the mentorship received throughout the tenure have been instrumental in bridging the gap between theoretical computer science and contemporary artificial intelligence engineering.")
add_body("I take immense pride in expressing my profound gratitude to the Management, Principal, and the Head of the Department of Computer Science and Engineering at Lakireddy Bali Reddy College of Engineering (LBRCE) for their unwavering support, encouragement, and academic facilitation.")
add_body("Finally, I thank my faculty mentors, project guides, parents, and peers whose encouragement and constructive critique enabled me to successfully complete the internship milestones and engineer the full-stack capstone project, the AI Powered Debt Relief & Financial Recovery Platform.")

doc.add_page_break()

# TABLE OF CONTENTS
add_heading1("TABLE OF CONTENTS")
toc_items = [
    ("Chapter 1: INTRODUCTION", ["1.1 Introduction to Internship", "1.2 Objectives of the Internship", "1.3 Scope of the Internship", "1.4 Internship Duration and Mode"]),
    ("Chapter 2: ORGANIZATION PROFILE", ["2.1 Company / Organization Overview", "2.2 Vision and Mission of the Organization", "2.3 Organization Structure", "2.4 Products, Services, or Technical Domains"]),
    ("Chapter 3: INTERNSHIP DOMAIN AND TECHNOLOGIES", ["3.1 Introduction to the Internship Domain", "3.2 Technologies and Tools Used", "3.3 Software, Platforms, and Frameworks", "3.4 Prerequisite Skills and Knowledge"]),
    ("Chapter 4: WORK PERFORMED DURING INTERNSHIP", ["4.1 Internship Work Plan and Schedule", "4.2 Tasks and Activities Performed", "4.3 Technical Training and Learning Activities", "4.4 Practical Exercises / Case Studies", "4.5 Project Description: AI Powered Debt Relief Platform", "4.6 Implementation and Results"]),
    ("Chapter 5: LEARNING OUTCOMES AND SKILL DEVELOPMENT", ["5.1 Technical Skills Acquired", "5.2 Problem-Solving and Analytical Skills", "5.3 Professional and Communication Skills", "5.4 Application of Classroom Knowledge", "5.5 Challenges Faced and Solutions"]),
    ("Chapter 6: CONCLUSION AND FUTURE SCOPE", ["6.1 Summary of Internship Experience", "6.2 Key Learning Outcomes", "6.3 Future Scope and Career Relevance"])
]
for ch, subs in toc_items:
    add_heading2(ch)
    for s in subs:
        add_bullet(s)

doc.add_page_break()

# CHAPTER 1
add_heading1("CHAPTER 1: INTRODUCTION")
add_heading2("1.1 Introduction to Internship")
add_body("In the contemporary technological landscape, artificial intelligence has evolved beyond predictive statistical analysis into generative, multimodal intelligence capable of understanding context, generating synthetic text, reasoning over complex workflows, and transforming enterprise software systems. Recognizing this paradigm shift, the Andhra Pradesh State Council of Higher Education (APSCHE) entered into a collaborative initiative with SmartBridge Educational Services Pvt. Ltd. and Google for Developers to launch the industry-aligned Google Cloud Generative AI Virtual Internship.")
add_body("This internship serves as an intensive, experiential learning conduit designed to transition undergraduate engineering students from theoretical algorithms to practical cloud-native AI engineering. As a B.Tech student in Computer Science and Engineering at Lakireddy Bali Reddy College of Engineering (JNTU Kakinada), this program provided me with the environment, computing credits, and structured pedagogical roadmap to master modern foundation models, prompt engineering paradigms, Large Language Model (LLM) APIs, and cloud deployment pipelines. The culmination of this learning journey was demonstrated through the ideation, architectural design, and deployment of an enterprise-grade web application: the AI Powered Debt Relief & Financial Recovery Platform.")

add_heading2("1.2 Objectives of the Internship")
add_bullet("Mastery of Generative AI Fundamentals: Grasping the architectural evolution of artificial intelligence from classical machine learning to transformer architectures, encoder-decoder networks, and self-attention mechanisms.")
add_bullet("Deep Dive into Google Cloud AI Ecosystem: Developing hands-on competency in utilizing Google Cloud Platform (GCP), Vertex AI, Google AI Studio, and the official Google Gen AI SDKs.")
add_bullet("Prompt Engineering and Multimodal Interaction: Formulating zero-shot, few-shot, and chain-of-thought prompting strategies to extract deterministic, structured JSON schemas and nuanced narrative explanations from foundation models (Gemini family).")
add_bullet("Responsible and Safe AI Development: Applying Google’s Responsible AI principles, including safety guardrails, hallucination minimization, bias mitigation, and data privacy safeguards.")
add_bullet("End-to-End System Integration: Synthesizing generative AI with full-stack software architecture—integrating frontend React applications, FastAPI Python microservices, relational SQLite/SQLAlchemy schemas, and deterministic mathematical verification layers.")

add_heading2("1.3 Scope of the Internship")
add_body("The scope of this internship extended across both conceptual and applied engineering:")
add_bullet("Theoretical Grounding: Exploration of Generative Adversarial Networks (GANs), Variational Autoencoders (VAEs), Transformer self-attention mechanisms, and the mechanics of LLM training (pre-training, instruction fine-tuning, Reinforcement Learning from Human Feedback - RLHF).")
add_bullet("Practical Cloud Labs: Completion of guided cloud labs hosted on Google Cloud Skills Boost and tracked via the myskillwallet.ai digital learning platform.")
add_bullet("Enterprise Software Development: Full architectural responsibility for developing a real-world financial recovery platform that bridges the gap between deterministic banking math (surplus calculation, EMI burdens, debt-to-income ratios) and generative intelligence (lender negotiation letters, behavioral recommendations).")

add_heading2("1.4 Internship Duration and Mode")
add_body("Duration: 2 Months (equivalent to 120 dedicated learning and project development hours).")
add_body("Mode: Virtual / Experiential Online Mode supported by weekly synchronous mentoring webinars, hands-on self-paced lab tracks on myskillwallet.ai, code repository reviews, and project milestone evaluations.")
add_body("Verification ID: VIP-GENAI-2026-0252, officially certified on July 27, 2026.")

# CHAPTER 2
add_heading1("CHAPTER 2: ORGANIZATION PROFILE")
add_heading2("2.1 Company / Organization Overview")
add_body("SmartBridge Educational Services Pvt. Ltd. is an established EdTech organization and career-readiness accelerator headquartered in Hyderabad, India. Recognized by Startup India and partnering with state technical education councils, SmartBridge bridges the gap between academia and industry through its experiential learning platform, SmartInternz, and its digital credentialing portal, Skill Wallet (myskillwallet.ai). SmartBridge collaborates directly with technology leaders—including Google for Developers, IBM, Salesforce, and AWS—to deliver practical, industry-certified virtual internship programs that equip engineering students with real-world project portfolios.")
add_body("Andhra Pradesh State Council of Higher Education (APSCHE): APSCHE is the statutory coordinating body established by the Government of Andhra Pradesh to oversee, plan, and elevate higher education standards across the state. Under its visionary skill development mandates, APSCHE actively collaborates with industry leaders to introduce credit-based internship programs that enhance graduate employability.")

add_heading2("2.2 Vision and Mission of the Organization")
add_bullet("Vision: To build an inclusive, industry-ready ecosystem of technical talent by providing students with hands-on learning experiences on transformative technologies.")
add_bullet("Mission: To democratize high-technology education through structured virtual internships and digital credentialing; to foster industry-academia collaboration addressing real-world industrial demands; and to empower engineering students across state universities like JNTUK with practical problem-solving capabilities, cloud competencies, and ethical AI development practices.")

add_heading2("2.3 Organization Structure")
add_body("SmartBridge operates through a coordinated institutional framework comprising Executive Leadership (led by Founder & CEO Amarendar Katkam), an Academic & Industry Mentorship Council (senior cloud architects and Google Developer Experts), Platform & Learning Operations (managing the myskillwallet.ai portal), and a University SPOC Network across participating colleges like Lakireddy Bali Reddy College of Engineering.")

add_heading2("2.4 Products, Services, or Technical Domains")
add_bullet("Skill Wallet (myskillwallet.ai): A digital skill verification platform that tracks modular competencies, stores verifiable course badges, and validates micro-credentials.")
add_bullet("SmartInternz: An experiential learning engine offering project-based virtual internships in Generative AI, Cloud Native Architecture, Cyber Security, IoT, and DevOps.")
add_bullet("Corporate Talent Solutions: Connecting pre-validated engineering graduates directly with enterprise hiring pipelines based on code evaluations and capstone portfolios.")

# CHAPTER 3
add_heading1("CHAPTER 3: INTERNSHIP DOMAIN AND TECHNOLOGIES")
add_heading2("3.1 Introduction to the Internship Domain")
add_body("The domain of Google Cloud Generative AI represents the confluence of hyper-scale cloud computing and advanced language modeling. Unlike traditional predictive machine learning models that map inputs to categorical labels or numerical values, Generative AI models generate novel text, code, structured records, and multimodal responses by modeling probability distributions over expansive token sequences. Within the Google Cloud ecosystem, Generative AI is anchored around Gemini—Google’s multimodal foundation model—and Vertex AI, an enterprise-grade platform for tuning, orchestrating, and serving AI solutions.")

add_heading2("3.2 Technologies and Tools Used")
add_bullet("Google Gemini 2.5 / 1.5 Flash: Foundation models leveraged for text understanding, strategic financial reasoning, and structured JSON output generation.")
add_bullet("Official Google Gen AI Python SDK (google-genai): The primary client interface for communicating asynchronously with Google’s model endpoints.")
add_bullet("Python 3.14: Core language utilized for backend development, data modeling, and mathematical analysis.")
add_bullet("FastAPI: Asynchronous, high-performance web framework providing automated OpenAPI/Swagger documentation, strict dependency injection, and Pydantic validation.")
add_bullet("SQLAlchemy 2.1 ORM: Object-Relational Mapping library managing relational entities, transactions, and user isolation.")
add_bullet("SQLite: Serverless, ACID-compliant database utilized for zero-configuration persistent storage.")
add_bullet("PyJWT & Bcrypt: Secure cryptographic hashing and JWT session management.")

add_heading2("3.3 Software, Platforms, and Frameworks")
add_bullet("Frontend Stack: React 19, Vite, TypeScript, Tailwind CSS v4, Lucide React icons, and Recharts.")
add_bullet("Cloud & Evaluation Platforms: MySkillWallet.ai, Google Cloud Skills Boost, Google AI Studio, and Qwiklabs.")
add_bullet("Testing & Verification: Pytest automated testing suite, HTTPX test client, and PowerShell CLI on Windows 11.")

add_heading2("3.4 Prerequisite Skills and Knowledge")
add_body("To succeed in this domain, competencies in Python, TypeScript, RESTful communication, asynchronous I/O, relational database normalization, and modern web application component lifecycles were synthesized.")

# CHAPTER 4
add_heading1("CHAPTER 4: WORK PERFORMED DURING INTERNSHIP")
add_heading2("4.1 Internship Work Plan and Schedule")
add_body("The 120-hour curriculum was conducted over 8 progressive weeks covering GenAI foundations, prompt design, Google AI Studio SDK integration, responsible AI ethics, capstone architecture design, full-stack implementation, and automated test verification.")

add_heading2("4.2 Tasks and Activities Performed")
add_bullet("Cloud Lab Execution: Configured Google Cloud projects, provisioned Gemini API credentials, and explored latency, tokens-per-second, and pricing across models.")
add_bullet("Prompt Strategy Benchmarking: Formulated system prompts requiring strict JSON outputs without conversational filler (temperature=0.3), ensuring reliable parsing by downstream applications.")
add_bullet("Database Architecture: Formulated normalized SQLite schema definitions across users, loans, analyses, letters, and payment records.")
add_bullet("Deterministic Financial Engineering: Implemented pure Python calculation algorithms ensuring financial metrics (surplus, DTI, EMI ratio, settlement amounts) are never hallucinated or entrusted to probabilistic model arithmetic.")
add_bullet("Fallback System Engineering: Architected a resilient dual-mode engine: when Gemini API keys are unconfigured or rate-limited, the application automatically engages a deterministic fallback engine with zero downtime.")

add_heading2("4.3 Technical Training and Learning Activities")
add_body("Completed all designated technical modules on myskillwallet.ai, covering Google Cloud Skills Boost hands-on labs, parameter tuning (temperature, top-P, top-K), tokenization, and vector search concepts.")

add_heading2("4.4 Practical Exercises / Case Studies")
add_body("Formulated multi-variable financial stress classification models and legal negotiation tone adaptation engines translating borrower facts into formal, polite, concise, or empathetic institutional requests.")

add_heading2("4.5 Project Description: AI Powered Debt Relief & Financial Recovery Platform")
add_body("The capstone project developed during the internship is titled 'AI Powered Debt Relief & Financial Recovery Platform'. It is an enterprise-grade web application engineered to assist distressed borrowers in understanding their debt burden, evaluating realistic settlement and restructuring scenarios, drafting legally compliant negotiation letters, and tracking debt recovery progress.")
add_body("Key scenarios implemented:")
add_bullet("Scenario 1: AI-Powered Settlement Recommendation: Evaluates total debt, monthly earnings, essential expenses, existing debt EMIs, and liquid savings. Calculates surplus, EMI ratios, and 3 Illustrative Scenarios (Conservative 35-45%, Balanced 50-60%, Restructure 75-85%). Employs Gemini for personalized borrower guidance.")
add_bullet("Scenario 2: Intelligent Negotiation Letter Generation: Formulates professional letters across 8 document types in 4 tones (Formal, Polite, Concise, Empathetic). Built-in rich editor with live preview, TXT download, PDF printing, version history, and a 6-point pre-sending safety checklist.")
add_bullet("Scenario 3: Financial Health Tracking & Loan Analysis: Full CRUD loan portfolio with search/filter/sort, Recharts interactive charts (Debt by Lender, Cash Flow, Stress Gauge), and Avalanche vs. Snowball payoff comparators.")

add_heading2("4.6 Implementation and Results")
add_body("The platform was implemented using a decoupled architecture with FastAPI backend and React 19 frontend. The entire automated test suite of 8 comprehensive test modules passed with 100% success (8 passed in 3.41s). The Vite frontend production build compiled cleanly with 0 type errors.")

# CHAPTER 5
add_heading1("CHAPTER 5: LEARNING OUTCOMES AND SKILL DEVELOPMENT")
add_heading2("5.1 Technical Skills Acquired")
add_bullet("Generative AI Engineering: Mastered the Gemini foundation model family using the official google-genai SDK, configuring temperature, safety filters, and structured schema responses.")
add_bullet("Prompt Engineering & System Design: Developed robust prompting architectures enforcing strict JSON data contracts for seamless integration with frontend components.")
add_bullet("Full-Stack Development: Built high-performance, asynchronous REST APIs with FastAPI, integrated Pydantic v2 schemas, and engineered responsive React 19 / TypeScript interfaces using Tailwind CSS v4.")
add_bullet("Database Modeling & Security: Implemented SQLAlchemy ORM schemas, database migrations, bcrypt password hashing, and user-isolated authorization layers.")
add_bullet("Financial Software Mathematics: Designed robust financial algorithms preventing negative surpluses, division-by-zero errors, and invalid debt-to-income percentages.")

add_heading2("5.2 Problem-Solving and Analytical Skills")
add_body("Addressed critical LLM hallucination risks in personal finance by strictly decoupling arithmetic from narrative generation—performing all numeric calculations deterministically in Python and utilizing Gemini strictly for personalized reasoning, talking points, and strategic explanations.")

add_heading2("5.3 Professional and Communication Skills")
add_body("Developed skills in formulating comprehensive technical documentation, architecture blueprints, API contracts, and adherence to clean software engineering practices.")

add_heading2("5.4 Application of Classroom Knowledge")
add_body("Synthesized core concepts from B.Tech CSE subjects at LBRCE including Design and Analysis of Algorithms (greedy sorting for Avalanche/Snowball), Database Management Systems (normalization and ACID compliance), and Web Technologies.")

add_heading2("5.5 Challenges Faced and Solutions")
add_bullet("Pydantic v2 Migration: Solved by adopting model_config = ConfigDict(from_attributes=True) syntax.")
add_bullet("SQLite In-Memory Testing: Solved by utilizing StaticPool in pytest conftest.py fixtures.")
add_bullet("Consumer Protection: Implemented mandatory pre-sending checklist in UI to safeguard borrowers.")

# CHAPTER 6
add_heading1("CHAPTER 6: CONCLUSION AND FUTURE SCOPE")
add_heading2("6.1 Summary of Internship Experience")
add_body("The two-month Google Cloud Generative AI Virtual Internship organized by SmartBridge in collaboration with APSCHE and Google for Developers has been an immensely rewarding educational milestone. It provided me with a structured pathway to transition from foundational programming into cloud-native artificial intelligence development.")

add_heading2("6.2 Key Learning Outcomes")
add_bullet("Competency in working with Google Cloud AI technologies, Vertex AI, Google AI Studio, and the official google-genai SDK.")
add_bullet("Proven ability to engineer full-stack systems combining deterministic Python backend logic, relational database schemas, and modern React interfaces.")
add_bullet("Understanding of the ethical, security, and consumer-protection considerations required when deploying AI in sensitive domains like personal finance.")
add_bullet("Successful verification and certification under ID VIP-GENAI-2026-0252.")

add_heading2("6.3 Future Scope and Career Relevance")
add_body("Future enhancements planned include integrating Retrieval-Augmented Generation (RAG) using Vector Search on Google Cloud to index regional banking regulations, and multimodal OCR document processing using Gemini. This experiential learning provides a strong foundation for a career in AI Engineering and Cloud Solutions Architecture.")

p_foot = doc.add_paragraph()
p_foot.paragraph_format.space_before = Pt(24)
r_foot = p_foot.add_run("Report Prepared and Submitted by:\nSRI CHARAN PERIKALA\nReg. No.: 24765A0523\nDepartment of Computer Science and Engineering\nLakireddy Bali Reddy College of Engineering (Autonomous)\nJNTU Kakinada\nCertificate Verification: VIP-GENAI-2026-0252\nDate: July 27, 2026")
r_foot.font.bold = True
r_foot.font.size = Pt(11)

target_path = Path(__file__).resolve().parent / "Internship_Report_Sri_Charan_Perikala.docx"
doc.save(str(target_path))
print(f"DOCX report successfully generated at {target_path}")
