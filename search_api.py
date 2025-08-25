from fastapi import FastAPI, Query, Depends, Header, HTTPException
import sqlite3, json

app = FastAPI()

def get_db():
    conn = sqlite3.connect("search.db")
    return conn

# API key security
def check_api_key(x_api_key: str = Header(...)):
    if x_api_key != "super-secret-key":
        raise HTTPException(status_code=403, detail="Forbidden")
    return True

@app.get("/search", dependencies=[Depends(check_api_key)])
def search_pdf(q: str = Query(..., min_length=2), db=Depends(get_db)):
    cur = db.cursor()
    cur.execute("SELECT id, type, content, page, bbox FROM documents WHERE documents MATCH ?", (q,))
    rows = cur.fetchall()
    results = [
        {"id": r[0], "type": r[1], "content": r[2], "page": r[3], "bbox": json.loads(r[4])}
        for r in rows
    ]
    if not results:
        raise HTTPException(status_code=404, detail="No results found")
    return {"results": results}
