# finance_chatbot
An assessment-grade financial chatbot built on structured CSV data, featuring rule-based intent detection, deterministic pandas logic, and strict fallback guardrails.



# PropertyLoop Chatbot 

An assessment-grade, data-grounded chatbot that answers finance-related questions using **only structured CSV data**.  
The project focuses on **correctness, determinism, and safety**, avoiding hallucinations and external dependencies.

---

##  Overview

The PropertyLoop Chatbot is designed to answer questions about:
- Fund performance
- Holdings
- Trades

All answers are computed directly from the provided CSV files using **deterministic pandas logic**.  
If a question cannot be answered from the data, the chatbot returns a strict fallback response.

---

##  Key Features

-  Uses only structured CSV files (`holdings.csv`, `trades.csv`)
-  Deterministic calculations using `pandas`
-  Strong guardrails to prevent hallucinations
-  No LLMs, no embeddings, no vector databases
-  No internet or external APIs
-  Fully testable with real data
-  Simple CLI-based chatbot interface

Fallback message for unsupported queries:
```

Sorry can not find the answer

```

---

## 📁 Project Structure

```

propertyloop_chatbot/
│
├── data/
│   ├── holdings.csv
│   └── trades.csv
│
├── eda/
│   └── eda_analysis.py
│
├── src/
│   ├── config.py
│   ├── data_loader.py
│   ├── eda_utils.py
│   ├── intent_router.py
│   ├── data_logic.py
│   ├── guardrails.py
│   └── chatbot.py
│
├── tests/
│   ├── test_data_logic.py
│   └── test_chatbot.py
│
├── main.py
└── README.md

````

---

## ▶️ How to Run

### 1️⃣ Install dependencies
```bash
pip install pandas pytest
````

### 2️⃣ Run the chatbot

```bash
python main.py
```

Type your question at the prompt.
Type `exit` or `quit` to stop.

---

##  Sample Questions for Testing

###  Supported Questions

#### Fund Performance (from `holdings.csv`)

* Which is the best performing fund by yearly PnL?
* Best performing fund by YTD
* Which fund has the highest PL_YTD?

#### Holdings

* Total holdings for HoldCo 1
* How many holdings does Ytum have?
* Total number of holdings for a portfolio

#### Trades

* Total trades for HoldCo 1
* How many trades does Ytum have?
* Number of trades for a given fund

#### Buy / Sell Trades (if present)

* Buy vs Sell trades for HoldCo 1
* How many Buy trades for a fund?

---

###  Unsupported Questions (Expected Fallback)

These will return:

```
Sorry can not find the answer
```

Examples:

* What is Bitcoin price today?
* Tell me about market trends
* What is the best stock to invest in?
* Who is the fund manager of HoldCo 1?

---

##  Guardrails & Safety

* Rule-based intent detection (no probabilistic guessing)
* No external data access
* No hallucinated answers
* Defensive handling for:

  * Unknown intents
  * Missing funds
  * Missing columns
  * Empty results
* Guaranteed fallback for unsupported queries

---

##  Why This Is NOT a RAG System

This project intentionally avoids Retrieval-Augmented Generation (RAG):

* No embeddings
* No vector stores
* No semantic search
* No LLM-based reasoning

Since the data is **fully structured**, deterministic data processing with `pandas` provides:

* Better correctness
* Full explainability
* Zero hallucination risk

---

##  Design Rationale

* Structured financial data is best handled with explicit data logic.
* Rule-based intent routing ensures predictable and auditable behavior.
* Behavior-based tests validate correctness using **real data**, not mock assumptions.
* The design prioritizes clarity, robustness, and assessment safety over complexity.

---

##  Testing

Run all tests using:

```bash
python -m pytest
```

Tests are designed to validate **behavior**, not hard-coded values, ensuring robustness against real-world datasets.

---

## Summary

This project demonstrates:

* Deterministic, data-grounded question answering
* Clear separation of intent detection and data logic
* Strong guardrails for unsupported queries
* A practical, production-inspired approach to structured financial data analysis

---

## 📌 Author

Debanick Banerjee
Data Science & AI developer



---

