import os
import sqlite3
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import google.generativeai as genai

app = FastAPI()

# إعداد مفتاح جوجل
genai.configure(api_key=os.environ.get("GOOGLE_API_KEY"))
model = genai.GenerativeModel('gemini-1.5-flash')

def init_db():
    conn = sqlite3.connect("app.db")
    conn.execute("CREATE TABLE IF NOT EXISTS sales (id INTEGER PRIMARY KEY, product TEXT, region TEXT, amount REAL, sale_date TEXT)")
    cur = conn.execute("SELECT count(*) FROM sales")
    if cur.fetchone()[0] == 0:
        conn.execute("INSERT INTO sales (product, region, amount, sale_date) VALUES ('Laptop', 'Cairo', 1500, '2026-01-15'), ('Phone', 'Alex', 800, '2026-02-10'), ('Tablet', 'Giza', 600, '2026-03-20')")
    conn.commit()
    conn.close()
init_db()

class Query(BaseModel):
    question: str

@app.post("/ask")
def ask(q: Query):
    prompt = f"You are an SQL expert. Convert the question to SQLite query. Table: sales (id, product, region, amount, sale_date). Question: {q.question}. Output ONLY the SQL query without any markdown formatting."
    
    response = model.generate_content(prompt)
    sql = response.text.strip().replace('```sql\n', '').replace('```', '').replace('```sqlite\n', '')
    
    try:
        conn = sqlite3.connect("app.db")
        conn.row_factory = sqlite3.Row
        rows = conn.execute(sql).fetchall()
        result = [dict(r) for r in rows]
        conn.close()
    except Exception as e:
        result = str(e)
    return {"sql": sql, "data": result}

@app.get("/", response_class=HTMLResponse)
def index():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()
