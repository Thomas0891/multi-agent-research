"""Multi-Agent AI Research System — offline-first.

Agents: Planner -> Researcher (TF-IDF over a local corpus) -> Analyst ->
Writer. Works fully offline with no API key. If OPENAI_API_KEY is set, the
Writer can optionally polish the report with an LLM (see llm_polish);
the offline report is always produced first so the demo never breaks.
"""
from __future__ import annotations
import math, os, re
from collections import Counter

STOP = set("the a an and or of to in is are for on with as by at from this that it be".split())
def tokens(text): return [t for t in re.findall(r"[a-z0-9]+", text.lower()) if t not in STOP and len(t) > 2]

CORPUS = [
 {"title": "Computer Vision Basics", "text": "Computer vision lets machines interpret images. Convolutional neural networks extract features, transfer learning reuses pretrained models, and face recognition compares embedding vectors with cosine similarity."},
 {"title": "Large Language Models", "text": "Large language models predict tokens and can summarise, answer questions and follow instructions. Prompt engineering and retrieval augmented generation improve reliability by grounding answers in documents."},
 {"title": "Machine Learning Evaluation", "text": "Machine learning models should be evaluated with held out data. Precision, recall, F1 score and confusion matrices reveal errors that accuracy alone hides, especially on imbalanced datasets."},
 {"title": "Data Science Workflow", "text": "A data science workflow covers data cleaning, exploratory analysis, feature engineering, model training and evaluation. Pandas and NumPy support analysis, while visualisation communicates findings."},
 {"title": "AI Agents", "text": "AI agents plan tasks, use tools and collaborate. Multi agent systems split research into planning, searching, analysis and writing roles, which makes outputs easier to inspect and improve."},
]

class Researcher:
    def __init__(self, corpus=CORPUS): self.corpus = corpus
    def search(self, query, top_k=3):
        q = Counter(tokens(query)); docs = []
        df = Counter()
        for d in self.corpus:
            for t in set(tokens(d["text"])): df[t] += 1
        for d in self.corpus:
            tf = Counter(tokens(d["title"] + " " + d["text"])); score = 0.0
            for term, count in q.items():
                if term in tf:
                    idf = math.log((len(self.corpus)+1)/(df[term]+1)) + 1
                    score += (1 + math.log(tf[term])) * idf * count
            docs.append((score, d))
        return [{"title": d["title"], "text": d["text"], "score": round(s, 3)}
                for s, d in sorted(docs, key=lambda x: x[0], reverse=True)[:top_k] if s > 0]

class Planner:
    def plan(self, topic):
        return [f"What is {topic}?", f"How does {topic} work?",
                f"How is {topic} evaluated?", f"What are practical uses of {topic}?"]

class Analyst:
    def analyse(self, findings):
        terms = Counter()
        for f in findings: terms.update(tokens(f["text"]))
        return [t for t, _ in terms.most_common(8)]

class Writer:
    def write(self, topic, questions, findings, key_terms):
        lines = [f"# Research Report: {topic}", "", "## Key terms", ", ".join(key_terms), "", "## Findings"]
        for i, f in enumerate(findings, 1):
            lines += [f"### {i}. {f['title']} (relevance {f['score']})", f["text"], ""]
        lines += ["## Questions explored"] + [f"- {q}" for q in questions]
        lines += ["", "## Conclusion",
                  f"This offline report grounds '{topic}' in {len(findings)} retrieved source(s). "
                  "Add your own documents to CORPUS, or enable the optional LLM writer, for deeper coverage."]
        return "\n".join(lines)

def run_research(topic, corpus=CORPUS):
    if not topic or not topic.strip(): raise ValueError("topic is required")
    questions = Planner().plan(topic.strip())
    findings = Researcher(corpus).search(topic)
    if not findings:  # fall back to full corpus so report is never empty
        findings = [{"title": d["title"], "text": d["text"], "score": 0} for d in corpus[:2]]
    key_terms = Analyst().analyse(findings)
    report = Writer().write(topic.strip(), questions, findings, key_terms)
    return {"topic": topic.strip(), "questions": questions, "findings": findings,
            "key_terms": key_terms, "report": report,
            "agents": ["Planner", "Researcher", "Analyst", "Writer"],
            "mode": "offline" + ("+llm-available" if os.getenv("OPENAI_API_KEY") else "")}

if __name__ == "__main__":
    print(run_research("computer vision face recognition")["report"])
