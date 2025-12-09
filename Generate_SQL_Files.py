import os
import dotenv
import httpx
from openai import AzureOpenAI
from langchain_openai import AzureChatOpenAI
import time
from typing import List
import sys

env_file = 'credentials.env'
dotenv.load_dotenv(env_file, override=True)
os.environ["AZURE_OPENAI_API_KEY"] = os.getenv("AZURE_OPENAI_API_KEY")
os.environ["AZURE_OPENAI_ENDPOINT"] = os.getenv("AZURE_OPENAI_ENDPOINT")

httpx_client = httpx.Client(http2=True, verify=False)
azure_chat = AzureChatOpenAI(
    openai_api_version="2024-02-01",
    azure_deployment='gpt-4o-mini',
    http_client=httpx_client
)

def print_typing_effect(text: str, delay: float = 0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def generate_sql_comparison(table: str) -> str:
    prompt = (
        f"Create a robust HANA SQL comparison script for the SAP table '{table}' "
        "to compare two systems, SysA and SysB. The script should check for missing "
        "fields and discrepancies in values, similar to the following example.  Be Sure to generate just the SQL code, no explantions or suggestions\n\n"
        "SELECT\n"
        "    CASE\n"
        "        WHEN LENGTH(\n"
        "            CASE\n"
        "                WHEN S4D.MNGRP IS NULL THEN 'Different - MNGRP is missing in S4D |' ELSE ''\n"
        "            END ||\n"
        "            ...\n"
        "        ) = 0\n"
        "        THEN 'Same'\n"
        "        ELSE TRIM(TRAILING ' |' FROM\n"
        "            CASE\n"
        "                WHEN S4D.MNGRP IS NULL THEN 'Different - MNGRP is missing in S4D |' ELSE ''\n"
        "            END ||\n"
        "            ...\n"
        "        )\n"
        "    END AS COMPARE_RESULTS,\n"
        "    ...\n"
        "FROM\n"
        "    (SELECT * FROM 'SysA'.'{table}' WHERE MANDT = '110') S4\n"
        "LEFT OUTER JOIN\n"
        "    (SELECT * FROM 'SysB'.'{table}' WHERE MANDT = '050') S4D\n"
        "ON\n"
        "    S4.MNGRP = S4D.MNGRP AND\n"
        "    S4.MNCOD = S4D.MNCOD AND\n"
        "    S4.ZSEQ = S4D.ZSEQ;"
    )
    
    response = azure_chat(prompt)
    return response.content

def save_sql_to_file(table: str, sql: str):
    file_name = f"{table}_comparison.sql"
    with open(file_name, 'w') as file:
        file.write(sql)
    print_typing_effect(f"Saved SQL comparison for {table} to {file_name}")

def process_tables(tables: List[str]):
    for table in tables:
        print_typing_effect(f"Processing table: {table}")
        sql_script = generate_sql_comparison(table)
        save_sql_to_file(table, sql_script)

if __name__ == "__main__":
    tables_to_process = ["ZMQ001", "LFA1"]  # Added LFA1 to the list of tables to process
    process_tables(tables_to_process)
