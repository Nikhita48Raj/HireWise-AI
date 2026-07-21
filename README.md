# 🚀 HireWise-AI

### AI-Powered Hiring Intelligence Platform using Machine Learning, NLP, Vector Search & LLMs

> **HireWise-AI** is a production-oriented AI recruitment platform that automates resume screening, candidate ranking, job matching, and interview assistance using Machine Learning, Natural Language Processing, semantic search, and Explainable AI.

The project combines traditional machine learning with modern AI techniques to build an intelligent hiring assistant capable of understanding resumes, ranking candidates based on job requirements, and providing transparent explanations for every recommendation.

---

## ✨ Key Features

### 📄 Resume Intelligence

* Resume parsing from PDF/DOCX
* Automatic skill extraction
* Experience and education analysis
* Structured candidate profile generation

### 🎯 Intelligent Candidate Matching

* Semantic resume-job matching using sentence embeddings
* Feature engineering based on skills, experience, education, and location
* Learning-to-Rank recommendation engine
* Hybrid ranking using semantic similarity and ML models

### 🤖 AI Hiring Assistant

* Resume Analysis Agent
* Job Matching Agent
* Interview Preparation Agent
* Explainable AI Agent

### 📊 Explainable AI

* Candidate ranking explanations
* Feature importance visualization
* SHAP-based model interpretation
* Skill gap analysis

### 📈 Recruiter Dashboard

* Job creation
* Resume uploads
* Candidate leaderboard
* Match explanations
* Analytics dashboard

---

# 🏗️ System Architecture

```
                    Recruiter Dashboard
                           │
                           ▼
                  FastAPI Backend APIs
                           │
        ┌──────────────────┼──────────────────┐
        ▼                  ▼                  ▼
 Resume Parser      Embedding Service     Interview Agent
        │                  │                  │
        ▼                  ▼                  ▼
 Structured Data     Vector Database     AI Evaluation
        │                  │
        └──────────┬───────┘
                   ▼
          Feature Engineering Pipeline
                   ▼
          Learning-to-Rank Model
          (XGBoost / LightGBM)
                   ▼
          Candidate Ranking Engine
                   ▼
        Explainability & Recommendations
```

---

# 🧠 Machine Learning Pipeline

```
Resume Upload
      │
      ▼
Text Extraction
      │
      ▼
Resume Cleaning
      │
      ▼
Skill & Entity Extraction
      │
      ▼
Sentence Embeddings
      │
      ▼
Feature Engineering
      │
      ▼
Candidate Ranking Model
      │
      ▼
Top-K Candidate Selection
      │
      ▼
Explainable AI Report
```

---

# 🛠️ Tech Stack

### Machine Learning

* Python
* Scikit-learn
* XGBoost
* LightGBM
* SHAP

### NLP

* Sentence Transformers
* Hugging Face Transformers
* spaCy
* PyMuPDF

### Backend

* FastAPI
* Uvicorn
* Pydantic

### Frontend

* Next.js
* React
* Tailwind CSS

### Databases

* PostgreSQL
* Redis
* ChromaDB / FAISS

### Deployment

* Docker
* GitHub Actions
* AWS / Render / Railway

---

# 📂 Project Structure

```
HireWise-AI
│
├── backend/
│   ├── api/
│   ├── agents/
│   ├── services/
│   ├── models/
│   ├── database/
│   └── utils/
│
├── frontend/
│
├── ml/
│   ├── dataset/
│   ├── preprocessing/
│   ├── feature_engineering/
│   ├── embeddings/
│   ├── training/
│   ├── evaluation/
│   └── inference/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── embeddings/
│
├── docs/
│
├── tests/
│
└── README.md
```

---

# ⚙️ Workflow

1. Recruiter creates a job description.
2. Candidates upload resumes.
3. Resumes are parsed into structured information.
4. Skills, experience, education, and certifications are extracted.
5. Semantic embeddings are generated for resumes and job descriptions.
6. Feature engineering combines semantic and structured information.
7. A Learning-to-Rank model scores every candidate.
8. Candidates are ranked according to relevance.
9. Explainable AI generates detailed reasoning for each recommendation.
10. Recruiters review ranked candidates through an interactive dashboard.

---

# 📊 Feature Engineering

The ranking model considers multiple signals:

* Skill overlap
* Semantic similarity
* Experience gap
* Education match
* Location compatibility
* Certification score
* Project relevance
* Technical assessment score
* Resume quality score

---

# 🤖 AI Agents

## Resume Analysis Agent

* Resume parsing
* Skill extraction
* Profile summarization

## Job Matching Agent

* Semantic retrieval
* Candidate ranking
* Match explanation

## Interview Agent

* Generates role-specific interview questions
* Evaluates candidate responses
* Provides performance feedback

## Explainability Agent

* Explains ranking decisions
* Highlights strengths
* Identifies missing skills

---

# 📈 Model Evaluation

The ranking system is evaluated using information retrieval metrics.

| Metric      | Purpose                      |
| ----------- | ---------------------------- |
| NDCG@K      | Ranking quality              |
| MAP@K       | Recommendation performance   |
| Precision@K | Top candidate accuracy       |
| Recall@K    | Relevant candidate retrieval |

---

# 🔮 Planned Enhancements

* Resume OCR support
* Multilingual resume parsing
* Resume plagiarism detection
* AI interview voice analysis
* Automated recruiter email generation
* Salary prediction
* Candidate career recommendations
* RAG-powered hiring assistant
* Reinforcement Learning from recruiter feedback
* Multi-agent hiring workflow

---

# 🚀 Getting Started

Clone the repository:

```bash
git clone https://github.com/your-username/HireWise-AI.git
cd HireWise-AI
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the backend:

```bash
uvicorn backend.app.main:app --reload
```

Run the frontend:

```bash
cd frontend
npm install
npm run dev
```

---

# 🎯 Future Roadmap

* [ ] Resume Parsing Engine
* [ ] Feature Engineering Pipeline
* [ ] Embedding Generation
* [ ] Vector Search
* [ ] Learning-to-Rank Model
* [ ] Explainable AI
* [ ] FastAPI Backend
* [ ] Next.js Dashboard
* [ ] AI Interview Assistant
* [ ] Docker Deployment
* [ ] CI/CD Pipeline
* [ ] Cloud Deployment

---

# 👩‍💻 Author

**Nikhita Raj**

B.Tech Computer Science Engineering, VIT Chennai

Machine Learning | Generative AI | NLP | LLMs | Intelligent Systems

Passionate about building AI systems that solve real-world problems through scalable machine learning and modern software engineering.
