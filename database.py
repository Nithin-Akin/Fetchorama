import sqlite3


DATABASE_NAME = "fetchorama.db"

def get_connection():
    return sqlite3.connect(DATABASE_NAME) #sqlite3.connect() establishes communication between your Python application and the SQLite database.

def create_table():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS repositories (
            id INTEGER PRIMARY KEY,
            name TEXT,
            description TEXT,
            url TEXT,
            stars INTEGER DEFAULT 0,
            forks INTEGER DEFAULT 0,
            language TEXT
        )
    ''')
    connection.commit()
    connection.close()

def save_repositories(repositories):
    connection = get_connection()
    cursor = connection.cursor()
    for i in repositories:
        cursor.execute(''' 
            INSERT INTO repositories (id, name, description, url, stars, forks, language)
            VALUES (?, ?, ?, ?, ?, ?, ?) 
            ON CONFLICT(id) DO UPDATE SET name=excluded.name, description=excluded.description, url=excluded.url, stars=excluded.stars, forks=excluded.forks, language=excluded.language
        ''', 
        (i["id"], 
         i["name"], 
         i["description"], 
         i["html_url"], 
         i["stargazers_count"], 
         i["forks_count"], 
         i["language"])
         ) # cursor.execute takes two args, the first is the SQL query, and the second is a tuple containing the values to be inserted into the query. The ? placeholders in the SQL query are replaced by the corresponding values from the tuple.
        
    connection.commit()
    connection.close()

def get_all_repositories():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute('SELECT * FROM repositories')
    data = cursor.fetchall() # Collect all the rows returned by that query and give them to me.
    connection.close()
    return data