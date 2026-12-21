
import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Tulsidas22@",
    database="campusconnect"
)

cursor = mydb.cursor()

# Display all events
cursor.execute("SELECT * FROM event")
events = cursor.fetchall()

for event in events:
    print("Event ID:", event[0])
    print("Event Name:", event[1])
    print("Event Date:", event[2])
    print("Location:", event[3])
    print("----------------------")

# Participant registration
studentID = int(input("Enter Student ID: "))
name = input("Enter your name: ")
email = input("Enter your email: ")
eventID = int(input("Enter Event ID: "))

cursor.execute(
    "SELECT * FROM participants WHERE studentID = %s OR participantEMAIL = %s",
    (studentID, email)
)

result = cursor.fetchone()

if result:
    print("Student ID or Email already registered!")

else:
    sql = """INSERT INTO participants
             (studentID, participantNAME, participantEMAIL, eventID)
             VALUES (%s, %s, %s, %s)"""

    values = (studentID, name, email, eventID)

    cursor.execute(sql, values)
    mydb.commit()

    print("Registration successful!")

# Close connection at the end
cursor.close()
mydb.close()
