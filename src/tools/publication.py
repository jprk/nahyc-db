"""A document that is not public yet (issue #49): an accepted candidate becomes a
document at once, but with the metadata of the queue only. It carries
`Document.pending_completion = 1` ("doplňuje se") until complete_documents.py has
given it its text, description, versions, keywords and relations; meanwhile the
public catalogue, the search, the exports and its own pages do not show it to a
visitor, a logged-in editor sees it with the label "doplňuje se".

The column is added by complete_documents.py (ensure_column()); the application
and the acceptance work without it as before (has_column()).
"""
COLUMN = "pending_completion"
LABEL = "doplňuje se"


def _rows(rows):
    return [tuple(r.values()) if isinstance(r, dict) else r for r in rows]


def has_column(cursor):
    cursor.execute(f"SHOW COLUMNS FROM Document LIKE '{COLUMN}'")
    return cursor.fetchone() is not None


def ensure_column(cursor):
    """Adds Document.pending_completion when missing; True when it did."""
    if has_column(cursor):
        return False
    cursor.execute(f"ALTER TABLE Document ADD COLUMN {COLUMN} TINYINT(1) NOT NULL DEFAULT 0")
    return True


def mark(cursor, document_id):
    """Marks a new document as not public yet (when the database has the column)."""
    if has_column(cursor):
        cursor.execute(f"UPDATE Document SET {COLUMN} = 1 WHERE id = %s", (document_id,))
        return True
    return False


def pending(cursor):
    """{id: identifier} of the documents not public yet."""
    if not has_column(cursor):
        return {}
    cursor.execute(f"SELECT id, identifier FROM Document WHERE {COLUMN} = 1")
    return {doc_id: identifier for doc_id, identifier in _rows(cursor.fetchall())}


def publish(cursor, ids):
    """Makes the documents `ids` public."""
    ids = list(ids)
    if ids:
        cursor.execute(f"UPDATE Document SET {COLUMN} = 0 WHERE id IN ({', '.join(['%s'] * len(ids))})", ids)
    return len(ids)


def public_condition(alias="d"):
    """SQL condition true for a public document (needs the column)."""
    return f"COALESCE({alias}.{COLUMN}, 0) = 0"


def main(argv=None):
    """Adds the column (dry run without --apply); used as a migration of the test database."""
    import argparse
    import pymysql
    from dotenv import dotenv_values
    import testdb
    parser = argparse.ArgumentParser(description="Adds Document.pending_completion (issue #49).")
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--quiet", action="store_true")
    parser.add_argument("--env-file", default=None)
    args = parser.parse_args(argv)
    env = dotenv_values(args.env_file or str(testdb.find_env_file(".env")))
    conn = pymysql.connect(host=env["DB_HOST"], port=int(env.get("DB_PORT") or 3306), user=env["DB_USER"],
                           password=env["DB_PASSWORD"], database=env["DB_NAME"], charset="utf8mb4")
    try:
        cur = conn.cursor()
        present = has_column(cur)
        if args.apply and not present:
            ensure_column(cur)
            conn.commit()
        print(f"{env['DB_NAME']}: Document.{COLUMN} "
              + ("present" if present else ("added" if args.apply else "missing (dry run — add --apply)")))
    finally:
        conn.close()
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
