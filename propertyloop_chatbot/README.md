# PropertyLoop Chatbot

This project is a small, assessment-grade chatbot that answers finance-related questions using ONLY two CSV files.

Key points:

- Answers are sourced strictly from `data/holdings.csv` and `data/performance.csv` using `pandas`.
- No LLMs, embeddings, or external data sources are used.
- If a requested answer cannot be found, the bot returns the exact fallback: "Sorry can not find the answer"

Run:

```bash
python main.py
```

Why this is NOT RAG:

- There are no vector stores, no embeddings, and no retrieval-augmented generation. All logic is deterministic, rule-based intent routing and pandas aggregations.

Guardrails:

- Rule-based intent detection
- Strict fallback responses for unknown intents, missing funds, missing columns, or empty results
