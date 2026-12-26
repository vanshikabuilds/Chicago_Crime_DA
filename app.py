from flask import Flask, jsonify, request, render_template
import sqlite3

app = Flask(__name__)

DATABASE = "chicago_crime.db"


#Database Connnection

def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

#Home-Dashboard

@app.route("/")
def home():
    return render_template("dashboard.html")



#CRUD-Read One crime

@app.route("/api/crimes/<int:crime_id>", methods=["GET"])
def get_crime(crime_id):

    conn = get_connection()

    row = conn.execute("""
        SELECT *
        FROM chicago_crime
        WHERE id = ?
    """, (crime_id,)).fetchone()

    conn.close()

    if row is None:
        return jsonify({
            "message": "Crime not found"
        }), 404

    return jsonify(dict(row))

#Create one crime

@app.route("/api/crimes", methods=["POST"])
def create_crime():

    data = request.get_json()

    if not data:
        return jsonify({
            "message": "Request body is required"
        }), 400

    required_fields = [
        "Date",
        "primary_type",
        "description",
        "arrest",
        "year"
    ]

    for field in required_fields:

        if field not in data:
            return jsonify({
                "message": f"{field} is required"
            }), 400

    conn = get_connection()

    cursor = conn.execute("""
        INSERT INTO chicago_crime
        (
            id,
            date,
            primary_type,
            description,
            arrest,
            Year
        )
        VALUES (
            (SELECT COALESCE(MAX(id), 0) + 1 FROM chicago_crime),
            ?, ?, ?, ?, ?
        )
    """, (
        data["Date"],
        data["primary_type"],
        data["description"],
        data["arrest"],
        data["year"]
    ))

    conn.commit()
 # Get the inserted id (we need to select max id again since it was just inserted)
    new_id = conn.execute("SELECT MAX(id) FROM chicago_crime").fetchone()[0]

    row = conn.execute("""
        SELECT *
        FROM chicago_crime
        WHERE id = ?
    """, (new_id,)).fetchone()

    conn.close()

    return jsonify(dict(row)), 201


#CRUD-Update Crime

@app.route("/api/crimes/<int:crime_id>", methods=["PUT"])
def update_crime(crime_id):

    data = request.get_json()

    if not data:
        return jsonify({
            "message": "Request body is required"
        }), 400

    conn = get_connection()

    existing = conn.execute("""
        SELECT *
        FROM chicago_crime
        WHERE id = ?
    """, (crime_id,)).fetchone()

    if existing is None:

        conn.close()

        return jsonify({
            "message": "Crime not found"
        }), 404

    conn.execute("""
        UPDATE chicago_crime
        SET
            date = ?,
            primary_type = ?,
            description = ?,
            arrest = ?,
            Year = ?
        WHERE id = ?
    """, (
        data.get("Date", existing["date"]),
        data.get("primary_type", existing["primary_type"]),
        data.get("description", existing["description"]),
        data.get("arrest", existing["arrest"]),
        data.get("year", existing["Year"]),
        crime_id
    ))

    conn.commit()

    row = conn.execute("""
        SELECT *
        FROM chicago_crime
        WHERE id = ?
    """, (crime_id,)).fetchone()

    conn.close()

    return jsonify(dict(row))

#CRUD-Delete Crime

@app.route("/api/crimes/<int:crime_id>", methods=["DELETE"])
def delete_crime(crime_id):

    conn = get_connection()

    existing = conn.execute("""
        SELECT *
        FROM chicago_crime
        WHERE id = ?
    """, (crime_id,)).fetchone()

    if existing is None:

        conn.close()

        return jsonify({
            "message": "Crime not found"
        }), 404

    conn.execute("""
        DELETE FROM chicago_crime
        WHERE id = ?
    """, (crime_id,))

    conn.commit()

    conn.close()

    return jsonify({
        "message": "Crime deleted successfully",
        "id": crime_id
    })

#Anayltical API-Crime By Year
@app.route("/api/crime-by-year", methods=["GET"])
def crime_by_year():

    conn = get_connection()

    rows = conn.execute("""
        SELECT
            Year AS year,
            COUNT(*) AS crime_count
        FROM chicago_crime
        WHERE Year IS NOT NULL
        GROUP BY Year
        ORDER BY Year
    """).fetchall()

    conn.close()

    return jsonify([
        dict(row) for row in rows
    ])


#Analytical API-Top Crimes

@app.route("/api/top-crimes", methods=["GET"])
def top_crimes():

    conn = get_connection()

    rows = conn.execute("""
        SELECT
            primary_type,
            COUNT(*) AS crime_count
        FROM chicago_crime
        WHERE primary_type IS NOT NULL
        GROUP BY primary_type
        ORDER BY crime_count DESC
        LIMIT 10
    """).fetchall()

    conn.close()

    return jsonify([
        dict(row) for row in rows
    ])

#Analytical API -arrest rate

@app.route("/api/arrest-rate", methods=["GET"])
def arrest_rate():

    conn = get_connection()

    row = conn.execute("""
        SELECT
            AVG(arrest) * 100 AS arrest_rate
        FROM chicago_crime
    """).fetchone()

    conn.close()

    rate = row["arrest_rate"]

    if rate is None:
        rate = 0

    return jsonify({
        "arrest_rate": round(rate, 2)
    })

#Analytical API-Crime by month

@app.route("/api/crime-by-month", methods=["GET"])
def crime_by_month():

    conn = get_connection()

    rows = conn.execute("""
        SELECT
            Month,
            COUNT(*) AS crime_count
        FROM chicago_crime
        WHERE Month IS NOT NULL
        GROUP BY Month
        ORDER BY Month
    """).fetchall()

    conn.close()

    return jsonify([
        dict(row) for row in rows
    ])

#Analytical API-crime-by-day
@app.route("/api/crime-by-day", methods=["GET"])
def crime_by_day():

    conn = get_connection()

    rows = conn.execute("""
        SELECT
            DayOfWeek,
            COUNT(*) AS crime_count
        FROM chicago_crime
        WHERE DayOfWeek IS NOT NULL
        GROUP BY DayOfWeek
        ORDER BY crime_count DESC
    """).fetchall()

    conn.close()

    return jsonify([
        dict(row) for row in rows
    ])

#Analytical API-top community Areas

@app.route("/api/top-community-areas", methods=["GET"])
def top_community_areas():

    conn = get_connection()

    rows = conn.execute("""
        SELECT
            community_code,
            COUNT(*) AS crime_count
        FROM chicago_crime
        WHERE community_code IS NOT NULL
        GROUP BY community_code
        ORDER BY crime_count DESC
        LIMIT 10
    """).fetchall()

    conn.close()

    return jsonify([
        dict(row) for row in rows
    ])


#Analytical API-crime -by -hour
@app.route("/api/crime-by-hour", methods=["GET"])
def crime_by_hour():

    conn = get_connection()

    rows = conn.execute("""
        SELECT
            strftime('%H', Date) AS hour,
            COUNT(*) AS crime_count
        FROM chicago_crime
        WHERE Date IS NOT NULL
        GROUP BY hour
        ORDER BY hour
    """).fetchall()

    conn.close()

    return jsonify([
        dict(row) for row in rows
    ])


#Analytical API-Crime by Category

@app.route("/api/crime-by-category", methods=["GET"])
def crime_by_category():

    conn = get_connection()

    rows = conn.execute("""
        SELECT
            primary_type,
            COUNT(*) AS crime_count
        FROM chicago_crime
        WHERE primary_type IS NOT NULL
        GROUP BY primary_type
        ORDER BY crime_count DESC
    """).fetchall()

    conn.close()

    return jsonify([
        dict(row) for row in rows
    ])

#Run Flask
if __name__ == "__main__":
    app.run()
