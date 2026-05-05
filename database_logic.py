import psycopg2

# ============================================================
# CONFIGURATION DE LA BASE DE DONNÉES
# Colle ici la chaîne de connexion fournie dans le TP
# ============================================================
DB_URL = "postgresql://crrae:crrae_umoa@postgresql34636-0.cloudclusters.net:34636/crrae_umoa?sslmode=require"


def get_connection():
    """Crée et retourne une connexion à la base de données PostgreSQL."""
    return psycopg2.connect(DB_URL)


def load_accounts_db():
    """
    Charge tous les comptes depuis la base de données.
    Retourne une liste de tuples : [(id, name, email, balance), ...]
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT id, name, email, balance FROM accounts ORDER BY id")
            return cur.fetchall()


def update_account_db(account_id, name, email, balance):
    """
    Met à jour un compte existant dans la base de données.
    """
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "UPDATE accounts SET name = %s, email = %s, balance = %s WHERE id = %s",
                (name, email, balance or 0, account_id)
            )
            conn.commit()