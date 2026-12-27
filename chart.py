
from config import DB_PASSWORD
import mysql.connector
import matplotlib.pyplot as plt

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password=DB_PASSWORD,
    database="campusconnect"
)

cursor = db.cursor()

sql = """
SELECT event.eventNAME, COUNT(participants.participantID)
FROM event
LEFT JOIN participants
ON event.eventID = participants.eventID
GROUP BY event.eventID, event.eventNAME
"""

cursor.execute(sql)

data = cursor.fetchall()

event_names = []
registrations = []

for row in data:
    event_names.append(row[0])
    registrations.append(row[1])

plt.bar(event_names, registrations)

plt.title("CampusConnect Event Turnout")
plt.xlabel("Events")
plt.ylabel("Number of Registrations")

plt.show()

cursor.close()
db.close()
