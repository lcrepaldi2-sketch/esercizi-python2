
import sqlite3
import requests

def main():
    users_data = risposta_users.json()
    posts_data = risposta_posts.json()

# Salvataggio utenti in tab. users.db
    conn_users = sqlite3.connect('users.db')
    cursor_users = conn_users.cursor()

    cursor_users.execute("""CREATE TABLE IF NOT EXISTS users
                          ( id INTEGER PRIMARY KEY,
                            name TEXT,
                            username TEXT,
                            email TEXT )
                            """)
    for user in users_data:
        cursor_users.execute(
            "INSERT OR REPLACE INTO users (id, name, username, email) VALUES (?, ?, ?, ?)",
            (user['id'], user['name'], user['username'], user['email'])
        )

    conn_users.commit()
    conn_users.close()

# Salvataggio posts in tab. posts.db
    conn_posts = sqlite3.connect('posts.db')
    cursor_posts = conn_posts.cursor()

    cursor_posts.execute("""CREATE TABLE IF NOT EXISTS posts
                              ( id INTEGER PRIMARY KEY,
                                userId INTEGER,
                                title TEXT,
                                body TEXT )
                                """)
    for post in posts_data:
        cursor_posts.execute(
            "INSERT OR REPLACE INTO posts (id, userId, title, body) VALUES (?, ?, ?, ?)",
            (post['id'], post['userId'], post['title'], post['body'])
        )

    conn_posts.commit()
    conn_posts.close()

#Esecuzione della JOIN tra i due database users.db e posts.db
    conn=sqlite3.connect('users.db')
    cursor=conn.cursor()

#Collegamento database posts.db alla connessione attuale con l'alias db_posts
    cursor.execute("ATTACH DATABASE 'posts.db' AS db_posts")

#Query con LEFT JOIN per includere anche eventuali utenti con 0 posts
    cursor.execute("""
            SELECT users.id, users.name,   
                   COUNT(db_posts.posts.id) AS numero_post 
              FROM users
              LEFT JOIN db_posts.posts ON users.id = db_posts.posts.userId
              GROUP BY users.id, users.name
              ORDER BY users.id   
              """)

    risultati=cursor.fetchall()

#Stampa prospetto utenti e numero di posts scritti
    print(f"{'ID':<4} | {'NOME UTENTE':<28} | {'POST SCRITTI'}")
    print("-" * 50)

    for row in risultati:
        print(f"{row[0]:<4} | {row[1]:<28} | {row[2]}")

    conn.close()

#Scaricamento dati users e posts dagli endpoint
url = "https://jsonplaceholder.typicode.com"
risposta_users = requests.get(f"{url}/users", timeout=10)
risposta_posts = requests.get(f"{url}/posts", timeout=10)

if risposta_users.status_code == 200:
    main()
else:
    print(f"Errore imprevisto. Status code: {risposta_users.status_code}")



