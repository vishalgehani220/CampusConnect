from config import DB_PASSWORD
from flask import Flask, render_template, request 
import mysql.connector

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="DB_PASSWORD",
        database="campusconnect"
    )

@app.route("/")
def home():
    return render_template("index.html")
@app.route("/aboutus")
def aboutus():
    return render_template("aboutus.html")

@app.route("/events")
def events():
    return render_template("events.html")

@app.route("/pastevents")
def pastevents():
    return render_template("pastevents.html")

@app.route("/upcomingevents")
def upcomingevents():
    return render_template("upcomingevents.html")

@app.route("/registration", methods=["GET", "POST"])
def registration():

    if request.method == "POST":

        name = request.form["full_name"]
        student_id = request.form["student_id"]
        email = request.form["email"]
        event_id = request.form["event_id"]

        db = get_db_connection()
        cursor = db.cursor()

        try:
            sql = """
                INSERT INTO participants
                (studentID, participantNAME, participantEMAIL, eventID)
                VALUES (%s, %s, %s, %s)
            """

            values = (student_id, name, email, event_id)

            cursor.execute(sql, values)
            db.commit()

            return render_template("thankyou.html")

        except mysql.connector.IntegrityError:
            return "You are already registered for this event!"

        finally:
            cursor.close()
            db.close()

    return render_template("registration.html")



if __name__ == "__main__":
    app.run(debug=True)
