import os
import time

import psycopg
from flask import Flask, redirect, render_template, request, url_for


app = Flask(__name__)


DB_HOST = os.getenv("DB_HOST", "training-db-rw")
DB_PORT = int(os.getenv("DB_PORT", "5432"))
DB_NAME = os.getenv("DB_NAME", "trainingdb")
DB_USER = os.getenv("DB_USER", "training_app")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")


def get_connection():
    return psycopg.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        connect_timeout=5,
    )


def initialize_database():
    last_error = None

    for attempt in range(30):
        try:
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute(
                        """
                        CREATE TABLE IF NOT EXISTS training_members (
                            id BIGSERIAL PRIMARY KEY,
                            name VARCHAR(150) NOT NULL,
                            lab_finished BOOLEAN NOT NULL DEFAULT FALSE,
                            created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
                            updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
                        );
                        """
                    )

                connection.commit()

            return

        except Exception as exc:
            last_error = exc
            print(
                f"Database connection attempt "
                f"{attempt + 1} failed: {exc}"
            )
            time.sleep(2)

    raise RuntimeError(
        f"Unable to initialize database: {last_error}"
    )


@app.get("/")
def index():
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT
                    id,
                    name,
                    lab_finished
                FROM training_members
                ORDER BY id ASC;
                """
            )

            members = cursor.fetchall()

    total = len(members)
    completed = sum(
        1 for member in members if member[2]
    )

    return render_template(
        "index.html",
        members=members,
        total=total,
        completed=completed,
    )


@app.post("/members")
def add_member():
    name = request.form.get(
        "name",
        "",
    ).strip()

    if name:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO training_members (name)
                    VALUES (%s);
                    """,
                    (name,),
                )

            connection.commit()

    return redirect(url_for("index"))


@app.post("/members/<int:member_id>/toggle")
def toggle_member(member_id):
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                UPDATE training_members
                SET
                    lab_finished = NOT lab_finished,
                    updated_at = NOW()
                WHERE id = %s;
                """,
                (member_id,),
            )

        connection.commit()

    return redirect(url_for("index"))


@app.get("/healthz")
def health():
    try:
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1;")
                cursor.fetchone()

        return {
            "status": "ok",
            "database": "connected",
        }, 200

    except Exception:
        return {
            "status": "error",
            "database": "unavailable",
        }, 503


initialize_database()
