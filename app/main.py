from fastapi import Query
from storage import get_messages

@app.get("/messages")
def list_messages(
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    from_msisdn: str | None = Query(None, alias="from"),
    since: str | None = None,
    q: str | None = None
):
    data, total = get_messages(
        limit=limit,
        offset=offset,
        from_msisdn=from_msisdn,
        since=since,
        q=q
    )

    return {
        "data": data,
        "total": total,
        "limit": limit,
        "offset": offset
    }
