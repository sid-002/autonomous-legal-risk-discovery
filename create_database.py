
import pandas as pd
import os

data = [
    {
        "document_id": "D001",
        "clause_id": "C001",
        "clause_text": "The supplier must provide 60 days written notice before termination.",
        "category": "Termination",
        "effective_date": "2025-01-01"
    },
    {
        "document_id": "D002",
        "clause_id": "C002",
        "clause_text": "The supplier must provide 30 days written notice before termination.",
        "category": "Termination",
        "effective_date": "2025-06-01"
    },
    {
        "document_id": "D003",
        "clause_id": "C003",
        "clause_text": "Payment must be completed within 15 days of receiving the invoice.",
        "category": "Payment",
        "effective_date": "2025-02-01"
    },
    {
        "document_id": "D004",
        "clause_id": "C004",
        "clause_text": "The buyer must complete payment within 30 days of receiving the invoice.",
        "category": "Payment",
        "effective_date": "2025-05-01"
    },
    {
        "document_id": "D005",
        "clause_id": "C005",
        "clause_text": "Confidential information must not be disclosed to unauthorized parties.",
        "category": "Confidentiality",
        "effective_date": "2025-03-01"
    },
    {
        "document_id": "D006",
        "clause_id": "C006",
        "clause_text": "Employees must protect confidential business information.",
        "category": "Confidentiality",
        "effective_date": "2025-04-01"
    },
    {
        "document_id": "D007",
        "clause_id": "C007",
        "clause_text": "The agreement expires on 31 December 2027.",
        "category": "Expiry",
        "effective_date": "2025-01-01"
    },
    {
        "document_id": "D008",
        "clause_id": "C008",
        "clause_text": "The contract shall remain valid until 31 December 2028.",
        "category": "Expiry",
        "effective_date": "2025-07-01"
    },
    {
        "document_id": "D009",
        "clause_id": "C009",
        "clause_text": "The service provider must maintain system availability of 99 percent.",
        "category": "Service Level",
        "effective_date": "2025-01-01"
    },
    {
        "document_id": "D010",
        "clause_id": "C010",
        "clause_text": "The service provider must maintain system availability of 95 percent.",
        "category": "Service Level",
        "effective_date": "2025-08-01"
    }
]

df = pd.DataFrame(data)

os.makedirs("dataset", exist_ok=True)

df.to_csv("dataset/legal_clauses.csv", index=False)

print("Dataset created successfully!")
print("Number of records:", len(df))
print(df.head())
