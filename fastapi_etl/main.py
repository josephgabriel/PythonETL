from fastapi import FastAPI
import sqlite3
import pandas as pd

app = FastAPI(title="API DE VENDAS", version="1.0")

def read_db(query: str):
    conn = sqlite3.connect("vendas.db")
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

@app.get("/")
def home():
    return {"message": "API de vendas está no ar!"}

@app.get("/vendas")
def get_all_vendas(): 
    df = read_db("SELECT * FROM vendas")
    return df.to_dict(orient="records")

@app.get("/vendas/{produto}")
def get_vendas_por_produto(produto: str):
    df = read_db(f"""
         SELECT * FROM vendas
         WHERE produto = '{produto}'
    """)

    return df.to_dict(orient="records")

