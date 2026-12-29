print("Starting program...", flush=True)

from config import DB_PASSWORD
import mysql.connector

print("Connecting to database...", flush=True)

mydb = mysql.connector.connect(
    host="127.0.0.1",
    user="root",
    password=DB_PASSWORD,
    database="campusconnect",
    connection_timeout=5
)

print("Database connected successfully!")

cursor = mydb.cursor()

# Display all events
cursor.execute("SELECT * FROM event")
events = cursor.fetchall()

print("\nAVAILABLE EVENTS")

for event in events:
    print("Event ID:", event[0])
    print("Event Name:", event[1])
    print("Event Date:", event[2])
    print("Location:", event[3])
    print("----------------------")

# Take participant details
studentID = int(input("Enter Student ID: "))
name = input("Enter your name: ")
email = input("Enter your email: ")
eventID = int(input("Enter Event ID: "))

# Check duplicate registration
cursor.execute(
    "SELECT * FROM participants WHERE studentID = %s AND eventID = %s",
    (studentID, eventID)
)

result = cursor.fetchone()

if result:
    print("You are already registered for this event!")

else:
    sql = """INSERT INTO participants
             (studentID, participantNAME, participantEMAIL, eventID)
             VALUES (%s, %s, %s, %s)"""

    values = (studentID, name, email, eventID)

    cursor.execute(sql, values)
    mydb.commit()

    print("Registration successful!")

cursor.close()
mydb.close()
