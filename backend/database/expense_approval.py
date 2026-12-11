
import sqlite3
import shutil
from pathlib import Path


DATABASE_PATH = Path(__file__).resolve().parent / "main.db"
BACKUP_PATH = DATABASE_PATH.with_name("main.db.before_approval.bak")


def migrate():
    if not DATABASE_PATH.exists():
        raise FileNotFoundError(
            f"Database not found: {DATABASE_PATH}"
        )

    # Create a backup before changing the database.
    if not BACKUP_PATH.exists():
        shutil.copy2(DATABASE_PATH, BACKUP_PATH)
        print(f"Database backup created: {BACKUP_PATH}")

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        cursor = connection.cursor()

        cursor.execute("PRAGMA table_info(Expenses)")
        columns = {
            column[1]
            for column in cursor.fetchall()
        }

        if not columns:
            raise RuntimeError("Expenses table was not found.")

        migrations = {
            "Status": """
                ALTER TABLE Expenses
                ADD COLUMN Status TEXT NOT NULL
                DEFAULT 'Pending'
                CHECK (Status IN ('Pending', 'Approved', 'Rejected'))
            """,
            "Approved_By": """
                ALTER TABLE Expenses
                ADD COLUMN Approved_By INTEGER
                REFERENCES Users(ID)
            """,
            "Approval_Date": """
                ALTER TABLE Expenses
                ADD COLUMN Approval_Date TEXT
            """,
            "Approval_Comment": """
                ALTER TABLE Expenses
                ADD COLUMN Approval_Comment TEXT
            """
        }

        for column, sql in migrations.items():
            if column not in columns:
                cursor.execute(sql)
                print(f"Added column: {column}")
            else:
                print(f"Already exists: {column}")

        connection.commit()

        cursor.execute("PRAGMA table_info(Expenses)")
        print("\nUpdated Expenses columns:")

        for column in cursor.fetchall():
            print(column[1])

        print("\nMigration completed successfully.")

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    migrate()


