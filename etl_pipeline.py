import json
import sqlite3

def etl_pipeline(input_json="sample_parsed.json", db_path="search.db"):
    # Load parsed data
    with open(input_json, "r") as f:
        parsed_data = json.load(f)

    conn = sqlite3.connect(db_path)
    cur = conn.cursor()

    # Create a searchable FTS5 table
    cur.execute("""
    CREATE VIRTUAL TABLE IF NOT EXISTS documents
    USING fts5(id, type, content, page, bbox, tokenize='porter');
    """)

    # Insert data into the table
    for i, item in enumerate(parsed_data):
        # pick appropriate content field
        content = item.get("text") or item.get("ocr_text") or item.get("csv") or ""
        cur.execute("""
            INSERT INTO documents (id, type, content, page, bbox) 
            VALUES (?, ?, ?, ?, ?)
        """, (
            str(i),
            item["type"],
            content,
            item["page"],
            json.dumps(item["bbox"])
        ))

    conn.commit()
    conn.close()
    print(f"ETL complete! Data loaded into {db_path}")
if __name__ == "__main__":
    etl_pipeline()
