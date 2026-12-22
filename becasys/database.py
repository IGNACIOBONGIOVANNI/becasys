import os
import sqlite3
import hashlib
import csv
from datetime import datetime


class Database:
    """Gestiona conexión y operaciones con SQLite para usuarios y verificaciones."""

    def __init__(self, db_path: str = "data/app.db") -> None:
        # Crear carpeta si no existe
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.db_path = db_path
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        self._init_schema()
        self._ensure_default_admin()

    def _init_schema(self) -> None:
        cur = self.conn.cursor()
        # Tabla usuarios
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL CHECK(role IN ('admin','becaria')),
                created_at TEXT NOT NULL
            )
            """
        )
        # Tabla verificaciones
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS verifications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                dni TEXT NOT NULL,
                process_type TEXT NOT NULL,
                status TEXT NOT NULL CHECK(status IN ('pendiente','aprobado','rechazado')),
                notes TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT,
                created_by TEXT NOT NULL
            )
            """
        )
        self.conn.commit()

    @staticmethod
    def hash_password(password: str) -> str:
        # Hash simple para validación local
        return hashlib.sha256(password.encode("utf-8")).hexdigest()

    def _ensure_default_admin(self) -> None:
        # Crear usuario admin por defecto si no existe
        if not self.get_user_by_username("admin"):
            self.create_user("admin", "admin123", "admin")

    # ---- Usuarios ----
    def get_user_by_username(self, username: str):
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM users WHERE username = ?", (username,))
        return cur.fetchone()

    def create_user(self, username: str, password: str, role: str) -> None:
        cur = self.conn.cursor()
        cur.execute(
            "INSERT INTO users (username, password_hash, role, created_at) VALUES (?,?,?,?)",
            (username, self.hash_password(password), role, datetime.utcnow().isoformat()),
        )
        self.conn.commit()

    def delete_user(self, username: str) -> None:
        cur = self.conn.cursor()
        cur.execute("DELETE FROM users WHERE username=?", (username,))
        self.conn.commit()

    def reset_password(self, username: str, new_password: str) -> None:
        cur = self.conn.cursor()
        cur.execute(
            "UPDATE users SET password_hash=? WHERE username=?",
            (self.hash_password(new_password), username),
        )
        self.conn.commit()

    def list_users(self):
        cur = self.conn.cursor()
        cur.execute("SELECT id, username, role, created_at FROM users ORDER BY username")
        return cur.fetchall()

    def validate_login(self, username: str, password: str):
        row = self.get_user_by_username(username)
        if not row:
            return False, None
        ok = row["password_hash"] == self.hash_password(password)
        return ok, row if ok else None

    # ---- Verificaciones ----
    def create_verification(
        self,
        full_name: str,
        dni: str,
        process_type: str,
        status: str,
        notes: str,
        created_by: str,
    ) -> int:
        cur = self.conn.cursor()
        cur.execute(
            """
            INSERT INTO verifications
            (full_name, dni, process_type, status, notes, created_at, updated_at, created_by)
            VALUES (?,?,?,?,?,?,?,?)
            """,
            (
                full_name,
                dni,
                process_type,
                status,
                notes,
                datetime.utcnow().isoformat(),
                None,
                created_by,
            ),
        )
        self.conn.commit()
        return cur.lastrowid

    def update_verification(
        self,
        vid: int,
        full_name: str,
        dni: str,
        process_type: str,
        status: str,
        notes: str,
    ) -> None:
        cur = self.conn.cursor()
        cur.execute(
            """
            UPDATE verifications
            SET full_name=?, dni=?, process_type=?, status=?, notes=?, updated_at=?
            WHERE id=?
            """,
            (
                full_name,
                dni,
                process_type,
                status,
                notes,
                datetime.utcnow().isoformat(),
                vid,
            ),
        )
        self.conn.commit()

    def delete_verification(self, vid: int) -> None:
        cur = self.conn.cursor()
        cur.execute("DELETE FROM verifications WHERE id=?", (vid,))
        self.conn.commit()

    def get_verification(self, vid: int):
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM verifications WHERE id=?", (vid,))
        return cur.fetchone()

    def search_verifications(
        self,
        full_name: str | None = None,
        dni: str | None = None,
        process_type: str | None = None,
        status: str | None = None,
    ):
        # Construir query dinámica con filtros
        q = "SELECT * FROM verifications WHERE 1=1"
        params: list[str] = []
        if full_name:
            q += " AND full_name LIKE ?"
            params.append(f"%{full_name}%")
        if dni:
            q += " AND dni LIKE ?"
            params.append(f"%{dni}%")
        if process_type and process_type != "":
            q += " AND process_type = ?"
            params.append(process_type)
        if status and status != "":
            q += " AND status = ?"
            params.append(status)
        q += " ORDER BY created_at DESC"
        cur = self.conn.cursor()
        cur.execute(q, params)
        return cur.fetchall()

    def export_csv(self, csv_path: str) -> None:
        # Exportar todas las verificaciones a CSV
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM verifications ORDER BY created_at DESC")
        rows = cur.fetchall()
        fieldnames = rows[0].keys() if rows else [
            "id","full_name","dni","process_type","status","notes","created_at","updated_at","created_by"
        ]
        os.makedirs(os.path.dirname(csv_path), exist_ok=True)
        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for r in rows:
                writer.writerow(dict(r))
