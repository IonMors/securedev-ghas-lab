
from fastapi import APIRouter, Query

from app.database import get_connection

router = APIRouter(prefix="/users", tags=["Users"])



@router.get("/search-vulnerable")
def search_users_vulnerable(name: str = Query(..., min_length=1)):
    """
    Remediated implementation.
    Kept under the original route temporarily for lab comparison.
    """
    query = """
        SELECT id, name, email
        FROM users
        WHERE name LIKE ?
    """

    search_pattern = f"%{name}%"

    with get_connection() as connection:
        rows = connection.execute(
            query,
            (search_pattern,),
        ).fetchall()

    return [dict(row) for row in rows]



@router.get("/search")
def search_users(name: str = Query(..., min_length=1)):
    """
    Secure implementation using a parameterized query.
    """
    query = """
        SELECT id, name, email
        FROM users
        WHERE name LIKE ?
    """

    search_pattern = f"%{name}%"

    with get_connection() as connection:
        rows = connection.execute(query, (search_pattern,)).fetchall()

    return [dict(row) for row in rows]

@router.get("/count")
def count_users():
    with get_connection() as connection:
        row = connection.execute(
            "SELECT COUNT(*) FROM users"
        ).fetchone()

    return {"total_users": row[0]}