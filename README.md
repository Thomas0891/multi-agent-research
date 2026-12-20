<div align="center">

# 🤖 Multi-Agent AI Research System

### A team of specialised AI agents that plan, research, analyse and write — offline-first

![Python 3](https://img.shields.io/badge/Python%203-informational?style=flat-square)
![LLMs](https://img.shields.io/badge/LLMs-informational?style=flat-square)
![RAG](https://img.shields.io/badge/RAG-informational?style=flat-square)
![LangChain-ready](https://img.shields.io/badge/LangChain-ready-informational?style=flat-square)
![Prompt Engineering](https://img.shields.io/badge/Prompt%20Engineering-informational?style=flat-square)
![No Dependencies](https://img.shields.io/badge/No%20Dependencies-informational?style=flat-square)

**Built by S Thomas · Final-year B.Tech CSE '27 · AI/ML Engineer**

</div>

---

## 📖 Overview

Single prompts give shallow answers. This system splits research into specialised agent roles — **Planner → Researcher → Analyst → Writer** — so each step is inspectable and the final report is grounded in retrieved documents (RAG-style) instead of hallucinated. It runs **fully offline** with TF-IDF retrieval over a local corpus, and can optionally polish the report with an LLM when `OPENAI_API_KEY` is set — the offline report is always produced first, so the demo never breaks.

## ✨ Features

- **Planner agent** — breaks a topic into research questions
- **Researcher agent** — TF-IDF retrieval over the document corpus (RAG grounding)
- **Analyst agent** — extracts key terms and themes from findings
- **Writer agent** — produces a structured Markdown research report
- **Optional LLM polish** — set `OPENAI_API_KEY` for LLM-refined writing
- **Animated dashboard** — watch each agent work step by step
- **Zero dependencies** — pure Python standard library

## 🏗️ Architecture

```text
Topic ──► 🧭 Planner ──► Research questions
                              │
              🔎 Researcher ──► TF-IDF retrieval (local corpus / RAG)
                              │
              📊 Analyst ─────► Key terms & themes
                              │
              ✍️ Writer ──────► Structured report (+ optional LLM polish)
```

## 🖼️ Dashboard / Screenshots

Run the project locally (steps below) and open the animated dark-glass dashboard at
**http://localhost:8000** — or simply open `dashboard.html` directly in your browser
for demo mode. To add screenshots to this README on GitHub, save images under
`docs/` and reference them like `![Dashboard](docs/dashboard.png)`.

## 🚀 Installation

> **Good news:** no external dependencies. Python 3.10+ standard library only.

```bash
# 1. Clone the repository
git clone https://github.com/Thomas0891/multi-agent-research.git

# 2. Enter the project folder
cd multi-agent-research

# 3. (Optional) verify Python
python3 --version
```

## ▶️ Run

```bash
# Start the dashboard + API server
python3 server.py
```

Then open **http://localhost:8000** in your browser.

```bash
# Or run the core engine demo in the terminal
python3 core.py
```

## 🧭 Usage — Step by Step

1. Start the server: `python3 server.py` and open http://localhost:8000
2. Enter a research topic (e.g. *computer vision* or *large language models*)
3. Watch the Planner generate research questions
4. See the Researcher retrieve the most relevant documents with relevance scores
5. Review key terms from the Analyst and the final structured report from the Writer
6. Optional: set `OPENAI_API_KEY` in your environment to enable LLM polishing
7. Run `python3 core.py` for a terminal demo report

## 🧪 Testing

```bash
python3 -m unittest discover -s tests -v
```

All unit tests should pass before you change any code — run them again after edits.

## 📁 Project Structure

```text
multi-agent-research/
├── core.py          # Tested core engine (pure Python)
├── server.py        # Local API + dashboard server (stdlib only)
├── dashboard.html   # Animated dashboard UI
├── static/          # Dashboard assets served by server.py
├── tests/           # Unit tests (unittest)
├── requirements.txt # No external dependencies
└── README.md        # You are here
```

## 🛠️ Tech Stack

`Python` · `LLMs` · `RAG` · `LangChain-ready design` · `TF-IDF` · `Prompt Engineering`

## 🔮 Future Improvements

- Web search tool for the Researcher agent (live sources with citations)
- LangChain / LangGraph orchestration with tool-calling agents
- Vector database embeddings instead of TF-IDF for semantic retrieval
- Critic agent that fact-checks the Writer's report against sources
- Export reports to PDF / Notion / Google Docs

## ⚠️ Honest Limitations

Local corpus is small by design for the offline demo — add documents to `CORPUS` in `core.py` or connect web/LLM tools for production. Retrieved text is quoted from the corpus; always verify facts before publishing a report.

---

## 👨‍💻 Author

**S Thomas** — Final-year B.Tech CSE '27 · AI/ML Engineer  
Machine Learning · Computer Vision · Generative AI

[![Portfolio](https://img.shields.io/badge/Portfolio-Visit-0ea5e9?style=for-the-badge)](https://portfolio-gamma-sable-67.vercel.app)
[![GitHub](https://img.shields.io/badge/GitHub-Thomas0891-181717?style=for-the-badge&logo=github)](https://github.com/Thomas0891)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0a66c2?style=for-the-badge&logo=linkedin)](https://www.linkedin.com/in/thomas-joseph28)

> Open to full-time AI/ML Engineer, Data Scientist and Data Analyst roles across India and remote from **Q2 2027**.

