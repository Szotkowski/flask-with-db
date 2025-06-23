import os
import mariadb
from flask import Flask
from dotenv import load_dotenv

# Načtení environmentálních proměnných z .env souboru
load_dotenv()

# Flask aplikace
app = Flask(__name__)

# Připojení k databázi
def connect_db():
    try:
        host = os.getenv("DB_HOST")
        user = os.getenv("DB_USER")
        password = os.getenv("DB_PASSWORD")
        database = os.getenv("DB_DATABASE")

        print(f"Connecting to DB: host={host}, user={user}, password={password}, database={database}")

        if not all([host, user, password, database]):
            raise ValueError("Missing one or more required DB environment variables")

        con = mariadb.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )

        return con

    except mariadb.Error as e:
        print(f"Chyba při připojování k MariaDB: {e}")
        raise

@app.route('/')
def home():
    return "Ahojte host:"


@app.route('/processlist')
def run_query():
    
    connection = connect_db()
    
    cursor = connection.cursor()
    cursor.execute("select * from tabulka;")  
    results = cursor.fetchall()
    to_return="<table>"
    for row in results:
        to_return= to_return + "<tr>"
        for cell in row:
            to_return= to_return + "<td>" + str(cell)+"</td>" 
        to_return= to_return + "</tr>"
    to_return= to_return + "</table>"
    
    connection.close()
    
    return to_return
    
@app.route('/connection_overload')
def connection_overload():
    
    #connect to db until it cannot connect
    connection = connect_db()
    
    try:
        while True:
            connection = connect_db()
            connection.close()
    except mariadb.OperationalError:
        pass
    
@app.route('/create_data_for_table')
def create_data_for_table():
    connection = connect_db()
    cursor = connection.cursor()
    while True:
        cursor.execute("insert into tabulka () values ();")
        cursor.execute("commit;")

    
    


if __name__ == '__main__':
    app.run(debug=True, host="0.0.0.0", port=5000)

