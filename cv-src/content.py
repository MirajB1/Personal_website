# -*- coding: utf-8 -*-
"""Single source of truth for CV content. ATS-safe: plain text only."""

NAME = "MIRAJ BHATTARAI"
HEADLINE = "Machine Learning  |  Full-Stack Development  |  Python"

CONTACT_LINE_1 = "Budhanilkantha, Kathmandu, Nepal  |  +977 9863977099  |  mirajbhattarai7@gmail.com"
CONTACT_LINE_2 = "mirajbhattarai.com.np  |  linkedin.com/in/miraj-bhattarai-1122b6265  |  github.com/MirajB1"

LINKS = {
    "mirajbhattarai7@gmail.com": "mailto:mirajbhattarai7@gmail.com",
    "mirajbhattarai.com.np": "https://www.mirajbhattarai.com.np",
    "github.com/MirajB1/Nepal-law-RAG-Q-A-bot": "https://github.com/MirajB1/Nepal-law-RAG-Q-A-bot",
    "github.com/MirajB1/Caf-order-agent-Python-n8n-": "https://github.com/MirajB1/Caf-order-agent-Python-n8n-",
    "github.com/MirajB1/IELTS_BOT": "https://github.com/MirajB1/IELTS_BOT",
    "github.com/MirajB1/Financial-Statement-Analyzer": "https://github.com/MirajB1/Financial-Statement-Analyzer",
    "linkedin.com/in/miraj-bhattarai-1122b6265": "https://www.linkedin.com/in/miraj-bhattarai-1122b6265/",
    "github.com/MirajB1": "https://github.com/MirajB1",
}

SUMMARY = (
    "Associate Machine Learning Engineer at Techkey Technology and freelance full-stack developer. Trains supervised "
    "and unsupervised models in Python, builds evaluated LLM applications (RAG, tool-using agents) and ships the "
    "REST APIs around them. Multi-hackathon winner."
)

SKILLS = [
    ("Languages", "Python, JavaScript, SQL, C, C++, Java"),
    ("Machine Learning and Data", "Scikit-learn, XGBoost, TensorFlow, PyTorch, OpenCV, Random Forest, Isolation Forest, "
                                  "Anomaly Detection, Classification, Regression, Feature Engineering, Fine-Tuning, "
                                  "NumPy, Pandas, Matplotlib, EDA"),
    ("LLMs and Agents", "RAG, Chroma, Sentence Transformers, Groq API, tool calling, JSON schema output, "
                        "prompt engineering, LLM evaluation, n8n"),
    ("Web, Data and Tools", "FastAPI, Flask, Node.js, REST APIs, React, Streamlit, MySQL, SQLite, MongoDB, Git, "
                            "Linux, Vercel, Azure"),
]

EXPERIENCE = [
    {
        "role": "Associate Machine Learning Engineer",
        "org": "Techkey Technology Pvt. Ltd., Kathmandu, Nepal",
        "dates": "Aug 2026 - Present",
        "bullets": [
            "Build vibration anomaly detection with Isolation Forest (unsupervised) to flag abnormal machine behaviour.",
            "Train and tune supervised learning models such as XGBoost and Random Forest, covering preprocessing, "
            "feature engineering, hyperparameter tuning and evaluation on accuracy, precision and recall.",
            "Fine-tune pre-trained models and benchmark each against its baseline; document datasets and results "
            "for reproducibility and refactor prototypes into modular Python reviewed by senior engineers.",
        ],
    },
    {
        "role": "Freelance Full-Stack Developer",
        "org": "Self-employed, Kathmandu, Nepal",
        "dates": "Nov 2025 - Present",
        "bullets": [
            "Built and deployed rajubhada.com.np for a utensil retailer: a bilingual shopfront with a point-of-sale "
            "and inventory system behind a login, over a REST API and relational database.",
            "Delivered a full-stack web app for a pest control company in Sydney: requirements, schema, API, UI, deployment.",
        ],
    },
]

PROJECTS = [
    {
        "title": "Nepal Law Q&A Bot - Retrieval-Augmented Generation (RAG)",
        "meta": "Personal demo  |  2026  |  github.com/MirajB1/Nepal-law-RAG-Q-A-bot",
        "stack": "",
        "bullets": [
            "RAG bot over Nepal's Labour Act 2017 and Consumer Protection Act 2018: section-based chunking (261 chunks), "
            "local bge-small embeddings in Chroma, Groq gpt-oss-120b answers that cite Act and section, Streamlit UI.",
            "32-question eval: retrieval hit@1 31/32, hit@2 32/32; cited answers 32/32 after a grader fix; 5/5 out-of-scope refused.",
        ],
    },
    {
        "title": "Cafe Order Agent - Tool-Using LLM Agent and n8n Automation",
        "meta": "Personal demo  |  2026  |  github.com/MirajB1/Caf-order-agent-Python-n8n-",
        "stack": "",
        "bullets": [
            "FastAPI agent (Groq gpt-oss-120b, tool calling) turning messy order emails into checked pickup orders, "
            "with Python validating each order and an n8n workflow in Docker handling retries, branching and logging.",
            "20-email eval incl. spam and prompt injection: status 19/20, items 17/17, pickup time 17/17, 0 unsafe confirmations.",
        ],
    },
    {
        "title": "IELTS Tutor Bot - Scoped LLM Assistant",
        "meta": "Personal demo  |  2026  |  github.com/MirajB1/IELTS_BOT",
        "stack": "",
        "bullets": [
            "Built an IELTS-only tutor on Groq with a strict JSON response schema and prompt rules that refuse "
            "off-topic and rule-override requests; scored 40/40 on a 40-prompt help-or-refuse eval on two runs.",
        ],
    },
    {
        "title": "SnapSpend - Financial Statement Analyzer (OCR)",
        "meta": "Personal project  |  2025  |  github.com/MirajB1/Financial-Statement-Analyzer",
        "stack": "",
        "bullets": [
            "Extracts transactions from bank statement images and PDFs with Tesseract OCR and PyMuPDF, categorizes "
            "them with rules in Pandas, and charts spending in a Flask web app.",
        ],
    },
]

EDUCATION = [
    {
        "degree": "B.Sc. Computer Science and Information Technology",
        "org": "Tribhuvan University - Madan Bhandari Memorial College, Kathmandu  |  "
               "CGPA 3.0+ across all semesters, no backlogs",
        "dates": "2023 - 2026",
        "detail": "",
    },
    {
        "degree": "Higher Secondary Education (NEB, +2 Science)",
        "org": "Liverpool International College, Kathmandu  |  CGPA 3.01",
        "dates": "2020 - 2022",
        "detail": "",
    },
]

ACHIEVEMENTS = [
    "Hackathon wins: TechSprint 2026 (NEC), Tech Conclave 2024, BPC Hackfest 2024. DataCamp Fellowship 2025.",
    "Lead Organizer, MBMC IdeaX 2025; Organizing Committee Member, Hult Prize at MBMC 2025.",
]
