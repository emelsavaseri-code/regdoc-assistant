# Each test has a question, plus either:
#   - "keywords" (facts the answer must contain) and "pages" (where the answer is), or
#   - "refusal": True (the document does not contain the answer).

TESTS = [
    {
        "question": "Who approves the risk tolerance for operational risk?",
        "keywords": ["board of directors", "once a year"],
        "pages": [5],
    },
    {
        "question": "Within what time must a cyber attack be reported to FINMA?",
        "keywords": ["24 hours", "72 hours"],
        "pages": [9, 10],
    },
    {
        "question": "When does this circular enter into force?",
        "keywords": ["1 january 2024"],
        "pages": [1],
    },
    {
        "question": "Which earlier FINMA circular does this circular replace?",
        "keywords": ["08/21"],
        "pages": [1],
    },
    {
        "question": "How long is the transitional period for ensuring operational resilience?",
        "keywords": ["two years"],
        "pages": [14],
    },
    {
        "question": "What must an institution do if critical data is stored outside of Switzerland?",
        "keywords": ["mitigat"],
        "pages": [10, 11],
    },
    {
        "question": "What must the institution define as part of the business continuity plan?",
        "keywords": ["drp"],
        "pages": [12],
    },
    {
        "question": "What are the capital requirements for credit risk?",
        "refusal": True,
    },
    {
        "question": "What is the weather in Zurich?",
        "refusal": True,
    },
    {
        "question": "Which Swiss bank has had the most operational risk incidents?",
        "refusal": True,
    },
    {
        "question": "Which Swiss bank has had the most operational risk incidents?",
        "refusal": True,
    },
    {
        "question": "What must the institution define as part of the BCP?",
        "keywords": ["drp"],
        "pages": [11, 12],
    },
]
 