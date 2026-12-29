from config import DB_PASSWORD
import mysql.connector
from pathlib import Path
from html import escape

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password=DB_PASSWORD,
    database="campusconnect"
)

cursor = mydb.cursor()

cursor.execute("""
    SELECT eventID, eventNAME
    FROM event
    WHERE eventDATE >= CURDATE()
    ORDER BY eventDATE
""")

events = cursor.fetchall()

options = ""

for event in events:
    print(event)
    options += f'<option value="{event[0]}">{escape(str(event[1]))}</option>\n'

root = Path(__file__).resolve().parent.parent
path = root / "pages" / "registration.html"

html = path.read_text(encoding="utf-8")

start = "<!-- OPTIONS_START -->"
end = "<!-- OPTIONS_END -->"

if start in html and end in html:
    before = html.split(start, 1)[0]
    after = html.split(end, 1)[1]

    html = before + start + "\n" + options + end + after

    path.write_text(html, encoding="utf-8")

    print("Registration updated successfully!")
else:
    print("HTML markers not found!")

cursor.close()
mydb.close()