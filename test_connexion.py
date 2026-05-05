from database_logic import get_connection

try:
    conn = get_connection()
    print("✅ Connexion réussie à la base de données !")
    conn.close()
except Exception as e:
    print(f"❌ Erreur de connexion : {e}")