from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

DATABASE = "farmaci.db"

def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/", methods=["GET"])
def index():
    search = request.args.get("search", "")
    tabella = request.args.get("tabella", "")

    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT * FROM farmaci WHERE 1=1"
    params = []

    # ricerca per NUMERO, MOLECOLA, NOME
    if search:
        query += """
        AND (
            NUMERO LIKE ?
            OR MOLECOLA LIKE ?
            OR NOME LIKE ?
        )
        """
        params.extend([f"%{search}%"] * 3)

    # filtro colonna A/B/C/D
    if tabella in ["A", "B", "C", "D"]:
        query += f" AND {tabella} > 0"

    query += " ORDER BY NUMERO ASC"

    cursor.execute(query, params)
    farmaci = cursor.fetchall()

    # ottieni dinamicamente tutte le colonne
    colonne = [description[0] for description in cursor.description]

    conn.close()

    return render_template("index.html",
                           farmaci=farmaci,
                           colonne=colonne,
                           search=search,
                           tabella=tabella)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)


