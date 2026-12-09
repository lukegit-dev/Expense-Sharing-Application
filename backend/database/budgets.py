from backend.database.database import get_connection


def migrate_budgets(conn):
    # Extend the existing table without removing old budgets or expenses.
    conn.execute("BEGIN IMMEDIATE")
    columns = {row[1] for row in conn.execute("PRAGMA table_info(Budgets_table)")}
    additions = {
        "Name": "TEXT NOT NULL DEFAULT 'Budget'",
        "Description": "TEXT NOT NULL DEFAULT ''",
        "Department_ID": "INTEGER REFERENCES Departments(ID)",
        "Status": "TEXT NOT NULL DEFAULT 'open'",
        "Expense_Scope": "TEXT NOT NULL DEFAULT 'all'",
        "Copied_From_ID": "INTEGER",
        "Created_By": "INTEGER",
        "Created_At": "TEXT"
    }
    for name, definition in additions.items():
        if name not in columns:
            conn.execute(f"ALTER TABLE Budgets_table ADD COLUMN {name} {definition}")
    if "Department_ID" not in columns:
        conn.execute("""UPDATE Budgets_table SET Department_ID =
            (SELECT ID FROM Departments WHERE Name = Budgets_table.Department)
            WHERE Department IS NOT NULL AND Department != ''""")
        # Unknown legacy department names must not become organisation-wide access.
        conn.execute("""UPDATE Budgets_table SET Status = 'closed'
            WHERE Department_ID IS NULL AND COALESCE(Department, '') != ''""")
    conn.execute("""CREATE TABLE IF NOT EXISTS Budget_Categories (
        Budget_ID INTEGER NOT NULL REFERENCES Budgets_table(ID) ON DELETE CASCADE,
        Category TEXT NOT NULL COLLATE NOCASE,
        PRIMARY KEY (Budget_ID, Category))""")
    # Older database snapshots predate these fields in database.py.
    expense_columns = {row[1] for row in conn.execute("PRAGMA table_info(Expenses)")}
    for name, definition in {"Title": "TEXT", "Amount": "NUMERIC", "Expense_Date": "TEXT", "Description": "TEXT"}.items():
        if name not in expense_columns:
            conn.execute(f"ALTER TABLE Expenses ADD COLUMN {name} {definition}")
    conn.commit()


if __name__ == "__main__":
    conn = get_connection()
    try:
        migrate_budgets(conn)
        print("Budget database ready")
    finally:
        conn.close()
