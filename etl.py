import pandas as pd
import sqlite3

def extract(path: str):
    df = pd.read_csv(path)
    return df

def transform(df: pd.DataFrame):
    df.columns = df.columns.str.strip()

    df["data_venda"] = pd.to_datetime(df["data_venda"])
    df["quantidade"] = df["quantidade"].astype(int)
    df["preco"] = df["preco"].astype(float)

    df["faturamento"] = df["quantidade"] * df["preco"]

    return df

def load(df: pd.DataFrame, db_path: str):
    conn = sqlite3.connect(db_path)
    df.to_sql("vendas", conn, if_exists="replace", index=False)
    conn.close()

if __name__ == "__main__":
    df = extract("data/vendas.csv")

    df_transformado = transform(df)

    load(df_transformado, "vendas.db")

    print("ETL concluido com sucesso!!")
    