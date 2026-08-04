from fastapi import FastAPI
import sqlite3

app = FastAPI(title="FinBank API")

# FLAW 1: hardcoded secret — Gitleaks + Semgrep should catch this
AWS_SECRET_KEY = "AKIAIOSFODNN7EXAMPLE"
DB_PASSWORD = "SuperSecret123!"

def get_db():
    conn = sqlite3.connect("finbank.db")
    return conn

@app.get("/")
def root():
    return {"service": "FinBank API", "status": "ok"}

@app.get("/account/{account_id}")
def get_account(account_id: str):
    conn = get_db()
    cursor = conn.cursor()
    # FLAW 2: SQL injection via f-string — Semgrep + CodeQL should catch this
    query = f"SELECT * FROM accounts WHERE id = '{account_id}'"
    cursor.execute(query)
    row = cursor.fetchone()
    conn.close()
    return {"account": row}

@app.get("/balance/{account_id}")
def get_balance(account_id: str):
    conn = get_db()
    cursor = conn.cursor()
    query = f"SELECT balance FROM accounts WHERE id = '{account_id}'"
    cursor.execute(query)
    row = cursor.fetchone()
    conn.close()
    return {"balance": row}