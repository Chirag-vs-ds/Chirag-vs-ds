# Hi, I'm Chirag Sharma

**AI/ML Engineer · Data Engineering · Full-Stack Software Developer**

I build practical, end-to-end systems that turn data, machine learning, and modern web technologies into usable software—from grounded RAG assistants and NLP pipelines to real-time desktop tools, interactive analytics apps, and full-stack platforms.

[GitHub](https://github.com/Chirag-vs-ds) · [Email](mailto:cs7112003@gmail.com)

---

## About Me

- Focused on **AI/ML engineering**, **data pipelines**, and **full-stack software development**.
- Experienced taking projects from data preprocessing and model training through **FastAPI/Flask APIs**, **SQL databases**, and **React / Next.js / Streamlit** interfaces.
- Committed to practical engineering fundamentals: reproducible pipelines, grounded LLM outputs with citations, privacy-conscious local inference, authentication, and automated testing.
- Built applied ML and software projects spanning civic tech, enterprise knowledge management, developer tooling, healthcare analytics, computer vision, and WebXR.
- Open to **AI/ML**, **Data Engineering**, and **Software Developer** internships and full-time roles.

---

## Featured Projects

### [GrievanceAI](https://github.com/Chirag-vs-ds/GrievanceAI)
*Full-stack AI grievance classification, tracking, and administration prototype*

- **Highlights:** Classifies free-text complaints across six categories using TF-IDF (unigrams/bigrams) and balanced Logistic Regression with top-three class scores and manual-review thresholds; provides illustrative department routing, rule-based priority, MySQL-backed tracking IDs, an admin analytics dashboard, and filterable audit logs.
- **Security & Architecture:** Next.js frontend proxying `/api/*` to FastAPI with Argon2id password hashing, signed JWTs in HttpOnly cookies, revocable database sessions, trusted-origin checks, and login throttling.
- **Stack:** `Next.js 16` · `React 19` · `TypeScript` · `Tailwind CSS 4` · `Recharts` · `Python` · `FastAPI` · `SQLAlchemy` · `MySQL 8.0` · `scikit-learn` · `Joblib` · `Argon2id` · `PyJWT`

### [BHEL Enterprise KnowledgeGPT](https://github.com/Chirag-vs-ds/bhel-knowledge-gpt)
*Enterprise Retrieval-Augmented Generation (RAG) knowledge management assistant*

- **Highlights:** Ingests PDF, DOCX, TXT, and MD documents with section-aware chunking into ChromaDB; answers natural-language queries with grounded re-ranked excerpts and clickable page citations; supports auto-detected Hinglish replies, SSE streaming, voice STT (Whisper/Gemini) with browser TTS, suggested training questions, and usage analytics.
- **Deployment & LLMs:** Containerized with Docker Compose and configurable across Gemini, OpenAI, and local Ollama models (with excerpt-only fallback when no LLM key is configured).
- **Stack:** `Python` · `FastAPI` · `React 18` · `TypeScript` · `Vite` · `ChromaDB` · `Sentence Transformers` · `PyMuPDF` · `python-docx` · `OpenAI` · `Gemini` · `Ollama` · `Docker`

### [InterviewCopilot](https://github.com/Chirag-vs-ds/InterviewCopilot)
*Local-first Windows desktop assistant for real-time interview practice*

- **Highlights:** Captures system audio via WASAPI loopback, resamples to 16 kHz with `soxr`, segments utterances using WebRTC VAD, transcribes locally on CPU with `faster-whisper` (`int8`), and streams tailored Gemini answers into a resizable always-on-top floating Qt overlay.
- **Privacy & Engineering:** Extracts confirmed facts locally from PDF/DOCX resumes with selective per-question context and anti-hallucination placeholders; stores API keys in Windows Credential Manager via `keyring`; emits content-free monotonic JSON latency metrics with automated `pytest` coverage.
- **Stack:** `Python 3.11` · `PySide6 (Qt)` · `faster-whisper` · `PyAudioWPatch` · `WebRTC VAD` · `soxr` · `NumPy` · `Google GenAI SDK` · `keyring` · `pypdf` · `python-docx` · `pytest`

### [RecyclAR](https://github.com/Chirag-vs-ds/recyclar) · [Live Demo](https://chirag-vs-ds.github.io/recyclar/RecyclAR_Demo.html)
*Browser-based WebXR augmented reality waste-sorting application*

- **Highlights:** Uses WebXR `hit-test` and `dom-overlay` for horizontal surface detection on ARCore-compatible Android Chrome; renders procedural low-poly 3D wet/dry waste bins and six sortable items with touch raycasting, instant feedback, scoring (up to 60 points), restart/reposition/exit controls, and unit-tested pure JS game rules.
- **Deployment:** Zero build step and zero backend dependencies, deployed via GitHub Pages.
- **Stack:** `JavaScript (ES Modules)` · `HTML5` · `CSS3` · `Three.js` · `WebXR` · `GitHub Pages` · `Node.js`

### [Women Safety AI](https://github.com/Chirag-vs-ds/women-safety-AI)
*Location-aware safety risk prediction and emergency alert dashboard*

- **Highlights:** Combines a trained `RandomForestClassifier` (latitude, longitude, hour, weekday) with state-level crime dataset lookups to classify **Safe**, **Medium Risk**, and **High Risk** areas; integrates live geolocation, Nominatim reverse geocoding, interactive Folium heatmaps, and one-click WhatsApp SOS alert link generation.
- **Stack:** `Python` · `Streamlit` · `scikit-learn` · `pandas` · `Joblib` · `Folium` · `streamlit-folium` · `Geopy`

### [GitHub Profile Explorer](https://github.com/Chirag-vs-ds/github-profile-explorer) · [Live Demo](https://chirag-vs-ds.github.io/github-profile-explorer/)
*Client-side GitHub profile analytics dashboard and PDF portfolio report generator*

- **Highlights:** Searches public GitHub profiles with input validation and stale-request cancellation; paginates up to 100 repositories per page with star/update sorting; visualizes primary language distribution with Chart.js; generates multi-page downloadable PDF portfolio reports (jsPDF + AutoTable); handles rate limits and retries; backed by 31 Node.js regression tests.
- **Deployment:** Frontend-only static web app calling the GitHub REST API directly, hosted on GitHub Pages.
- **Stack:** `JavaScript` · `HTML5` · `CSS3` · `GitHub REST API` · `Chart.js` · `jsPDF` · `jsPDF-AutoTable` · `GitHub Pages`

---

## More Public Projects

| Project | Domain | Summary | Tech Stack |
| --- | --- | --- | --- |
| [Echoprep](https://github.com/Chirag-vs-ds/Echoprep) | AI / Desktop | Windows interview practice overlay supporting WASAPI loopback, local `faster-whisper` or Deepgram STT, and Groq/Gemini/Ollama streaming | Python, Tkinter, faster-whisper, Deepgram, NumPy |
| [PrepAI Study Platform](https://github.com/Chirag-vs-ds/prepai-study-platform) | Full-Stack / RAG | Study platform combining a Next.js UI with a FastAPI, LangChain, ChromaDB, PostgreSQL, and Gemini backend | Next.js, TypeScript, FastAPI, LangChain, ChromaDB, PostgreSQL |
| [Traffic Congestion Prediction](https://github.com/Chirag-vs-ds/Traffic-Congestion-Prediction-System) | ML / Web | End-to-end pipeline predicting congestion levels and traffic volume from time and weather features | Python, scikit-learn, pandas, NumPy, Streamlit |
| [Hospital Readmission Risk Analyzer](https://github.com/Chirag-vs-ds/Hospital-Readmission-Risk-Analyzer) | Data / Healthcare | MySQL-backed explainable rule-based readmission risk scoring and cost-saving analytics dashboard | Python, MySQL, pandas, NumPy, Streamlit |
| [Face Recognition Attendance](https://github.com/Chirag-vs-ds/Face-Recognition-Attendance-System) | Computer Vision | Real-time face detection/recognition with duplicate prevention and automated attendance logging | Python, OpenCV (Haar Cascade, LBPH), NumPy, MySQL |
| [E-commerce Recommender System](https://github.com/Chirag-vs-ds/ecommerce-recommender-system) | ML / RecSys | Hybrid recommender combining collaborative filtering, content-based filtering, and SVD matrix factorization | Python, pandas |
| [Fake News Detection ML](https://github.com/Chirag-vs-ds/fake-news-detection-ml) | NLP / ML | Compares Logistic Regression, Decision Tree, Gradient Boosting, and Random Forest using TF-IDF (~45K articles) | Python, scikit-learn, pandas, Matplotlib, Seaborn |
| [F1 Winner Predictor](https://github.com/Chirag-vs-ds/F1-winner-prediction1) | ML / Web | Flask web application predicting Grand Prix winners from historical driver, constructor, and track features | Python, Flask, scikit-learn, HTML/CSS, Bootstrap |

---

## Technical Skills

| Category | Verified Technologies |
| --- | --- |
| **Languages** | Python, TypeScript, JavaScript, SQL, Java, HTML5, CSS3 |
| **AI / ML & NLP** | scikit-learn, TF-IDF, Classification & Regression, Recommender Systems (SVD), RAG, Sentence Transformers, ChromaDB, LangChain, faster-whisper, WebRTC VAD, OpenCV, Google Gemini API, OpenAI API, Ollama |
| **Backend & APIs** | FastAPI, Flask, Pydantic, SQLAlchemy, Uvicorn, REST APIs, Server-Sent Events (SSE), Argon2id, JWT Auth |
| **Frontend & Visualization** | Next.js, React, Vite, Tailwind CSS, Streamlit, Recharts, Chart.js, Folium, Three.js, WebXR, PySide6 (Qt) |
| **Data & Databases** | pandas, NumPy, Matplotlib, Seaborn, MySQL, PostgreSQL, SQLite, Jupyter Notebook, PyMuPDF, pypdf, python-docx |
| **Tooling & Testing** | Docker, Docker Compose, Git, GitHub, GitHub Pages, pytest, Node.js test runner, VS Code |

---

## GitHub Analytics & Contributions

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=Chirag-vs-ds&theme=github_dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=Chirag-vs-ds&theme=default" />
    <img alt="Chirag Sharma's GitHub profile summary and contributions chart" src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=Chirag-vs-ds&theme=default" width="100%" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=Chirag-vs-ds&show_icons=true&hide_border=true&hide_rank=true&theme=github_dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://github-readme-stats.vercel.app/api?username=Chirag-vs-ds&show_icons=true&hide_border=true&hide_rank=true&theme=default" />
    <img alt="Chirag Sharma's GitHub Stats" src="https://github-readme-stats.vercel.app/api?username=Chirag-vs-ds&show_icons=true&hide_border=true&hide_rank=true&theme=default" height="165" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=Chirag-vs-ds&layout=compact&hide_border=true&exclude_repo=prepai-study-platform&theme=github_dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=Chirag-vs-ds&layout=compact&hide_border=true&exclude_repo=prepai-study-platform&theme=default" />
    <img alt="Chirag Sharma's Top Languages (excluding vendored virtual environment)" src="https://github-readme-stats.vercel.app/api/top-langs/?username=Chirag-vs-ds&layout=compact&hide_border=true&exclude_repo=prepai-study-platform&theme=default" height="165" />
  </picture>
</p>

### Contribution Activity

<p align="center">
  <img alt="Chirag Sharma's GitHub contribution calendar" src="https://ghchart.rshah.org/2ea44f/Chirag-vs-ds" width="100%" />
</p>

<sub>Language breakdown excludes <code>prepai-study-platform</code> because that repository contains a committed Python virtual environment that distorts repository-level language stats.</sub>

---

## Connect

- **GitHub:** [github.com/Chirag-vs-ds](https://github.com/Chirag-vs-ds)
- **Email:** [cs7112003@gmail.com](mailto:cs7112003@gmail.com)
