import sqlite3
from config import DATABASE_URL

db_path = DATABASE_URL.replace("sqlite:///", "")

def get_messages(limit, offset, from_msisdn=None, since=None, q=None):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    filters = []
    params = []

    if from_msisdn:
        filters.append("from_msisdn = ?")
        params.append(from_msisdn)

    if since:
        filters.append("ts >= ?")
        params.append(since)

    if q:
        filters.append("LOWER(text) LIKE ?")
        params.append(f"%{q.lower()}%")

    where_clause = ""
    if filters:
        where_clause = "WHERE " + " AND ".join(filters)

    # total count
    total_query = f"SELECT COUNT(*) FROM messages {where_clause}"
    cur.execute(total_query, params)
    total = cur.fetchone()[0]

    # data query
    data_query = f"""
        SELECT message_id, from_msisdn, to_msisdn, ts, text
        FROM messages
        {where_clause}
        ORDER BY ts ASC, message_id ASC
        LIMIT ? OFFSET ?
    """
    cur.execute(data_query, params + [limit, offset])
    rows = cur.fetchall()

    data = [dict(row) for row in rows]

    conn.close()
    return data, total
