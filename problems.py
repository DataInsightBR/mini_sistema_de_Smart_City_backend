from fastapi import APIRouter
import sqlite3
from schemas import Problem


router = APIRouter(
    prefix="/api/problems",
    tags=["Problems"]
)

DB = "smartcity_demo.db"


@router.get("/")
def get_problems():

    conn = sqlite3.connect(DB)

    conn.row_factory = sqlite3.Row

    cur = conn.cursor()

    cur.execute("""
        SELECT *
        FROM urban_problems
    """)

    data = [
        dict(row)
        for row in cur.fetchall()
    ]

    conn.close()

    return data




@router.post("/")
def create_problem(problem: Problem):

    conn = sqlite3.connect(DB)
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO urban_problems
        (
            category,
            description,
            latitude,
            longitude,
            status
        )
        VALUES (?, ?, ?, ?, ?)
    """,
    (
        problem.category,
        problem.description,
        problem.latitude,
        problem.longitude,
        "aberto"
    ))

    conn.commit()
    conn.close()

    return {
        "message": "Problema cadastrado"
    }

@router.delete("/{id}")
def delete_problem(id: int):

    conn = sqlite3.connect(DB)
    cur = conn.cursor()

    cur.execute(
        "DELETE FROM urban_problems WHERE id = ?",
        (id,)
    )

    conn.commit()

    deleted = cur.rowcount

    conn.close()

    return {
        "deleted": deleted
    }