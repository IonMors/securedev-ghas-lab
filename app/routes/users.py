
from fastapi import APIRouter, HTTPException, Query

from app.database import (
    get_connection,
    get_user_by_email,
    search_users_by_name,
)

router = APIRouter(prefix="/users", tags=["Users"])



@router.get("/search-vulnerable")
def search_users_vulnerable(name: str = Query(..., min_length=1)):
    """Backward-compatible route alias using the safe query implementation."""
    rows = search_users_by_name(name)

    return [dict(row) for row in rows]



@router.get("/search")
def search_users(name: str = Query(..., min_length=1)):
    """
    Secure implementation using a parameterized query.
    """
    rows = search_users_by_name(name)

    return [dict(row) for row in rows]


@router.get("/by-email-vulnerable")
def get_user_by_email_vulnerable(email: str = Query(..., min_length=1)):
    """Backward-compatible route alias using the safe query implementation."""
    row = get_user_by_email(email)

    if row is None:
        raise HTTPException(status_code=404, detail="User not found")

    return dict(row)


@router.get("/count")
def count_users():
    with get_connection() as connection:
        row = connection.execute(
            "SELECT COUNT(*) FROM users"
        ).fetchone()

    return {"total_users": row[0]}
