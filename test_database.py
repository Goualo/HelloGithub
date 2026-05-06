import pytest
from database_logic import load_accounts_db, update_account_db


def test_load_accounts_db(mocker):
    """
    Vérifie que load_accounts_db retourne bien les données
    que la base de données (simulée) lui envoie.
    """
    # 1. PRÉPARATION — On simule (mock) la connexion à la base de données
    mock_connect = mocker.patch('database_logic.psycopg2.connect')
    
    # Données fictives que la "base de données simulée" va retourner
    fake_data = [
        (1, 'Alice', 'alice@email.com', 1000),
        (2, 'Bob', 'bob@email.com', 2000)
    ]
    
    # On configure le curseur simulé pour retourner nos fake_data
    mock_cursor = mock_connect().__enter__().cursor().__enter__()
    mock_cursor.fetchall.return_value = fake_data
    
    # 2. APPEL de la fonction à tester
    result = load_accounts_db()
    
    # 3. ASSERTIONS (vérifications)
    
    # Vérifie que la bonne requête SQL a été exécutée
    mock_cursor.execute.assert_called_once_with(
        "SELECT id, name, email, balance FROM accounts ORDER BY id"
    )
    
    # Vérifie que le résultat correspond aux données simulées
    assert result == fake_data