
from fastapi import APIRouter, Query

from app.database import get_connection

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/search-vulnerable")
def search_users_vulnerable(name: str = Query(..., min_length=1)):
    """
    Intentionally vulnerable endpoint for the local security lab.
    Do not use this pattern in production.
    """
    query = f"SELECT id, name, email FROM users WHERE name LIKE '%{name}%'"

    with get_connection() as connection:
        rows = connection.execute(query).fetchall()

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
