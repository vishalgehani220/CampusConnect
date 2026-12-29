
from config import DB_PASSWORD
import mysql.connector
from pathlib import Path
from html import escape
from datetime import datetime

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password=DB_PASSWORD,
    database="campusconnect"
)

cursor = mydb.cursor()

print("===== ADD NEW EVENT =====")

name = input("Enter event name: ")
date = input("Enter event date (YYYY-MM-DD): ")
location = input("Enter event location: ")

# Display available organizers
cursor.execute("SELECT * FROM organizers")

for organizer in cursor.fetchall():
    print(organizer)

organizerID = int(input("Enter organizer ID: "))
category = input("Enter event category: ")
description = input("Enter event description: ")
time = input("Enter event time: ")
image = input("Enter image filename: ")

# Locate project folders
root = Path(__file__).resolve().parent.parent
path = root / "pages" / "upcomingevents.html"
image_path = root / "images" / image

# Validate event date
event_date = datetime.strptime(date, "%Y-%m-%d")
formatted_date = event_date.strftime("%d %B %Y")

# Check image and HTML file
if not image_path.is_file():
    print("Image not found in images folder!")
    cursor.close()
    mydb.close()
    exit()

html = path.read_text(encoding="utf-8")

marker = "<!-- NEW_EVENTS -->"

if marker not in html:
    print("HTML marker not found!")
    cursor.close()
    mydb.close()
    exit()

# Save event in MySQL
sql = """INSERT INTO event
         (eventNAME, eventDATE, location, organizerID)
         VALUES (%s, %s, %s, %s)"""

values = (name, date, location, organizerID)

cursor.execute(sql, values)
mydb.commit()

print("Event added to database successfully!")

# Generate HTML card
new_card = f"""
      <div class="col-lg-4 col-md-6">
        <div class="card event-card h-100">

          <div class="event-image-wrap">
            <img src="../images/{escape(image)}"
                 class="card-img-top"
                 alt="{escape(name)}">

            <span class="event-category">
              {escape(category)}
            </span>
          </div>

          <div class="card-body">

            <h5 class="card-title">
              {escape(name)}
            </h5>

            <p class="card-text">
              {escape(description)}
            </p>

            <ul class="event-details">
              <li>📅 {formatted_date}</li>
              <li>🕘 {escape(time)}</li>
              <li>📍 {escape(location)}</li>
            </ul>

          </div>

          <div class="card-footer bg-transparent border-0 pb-3">
            <a href="registration.html"
               class="btn btn-event w-100">
               Register Now
            </a>
          </div>

        </div>
      </div>
"""

# Update upcoming events page
html = html.replace(marker, new_card + marker, 1)

path.write_text(html, encoding="utf-8")

print("Website updated successfully!")
print("Refresh your Upcoming Events page.")

# Update registration dropdown
cursor.execute("""
    SELECT eventID, eventNAME
    FROM event
    WHERE eventDATE >= CURDATE()
    ORDER BY eventDATE
""")

events = cursor.fetchall()

options = ""

for event in events:
    options += f'<option value="{event[0]}">{escape(str(event[1]))}</option>\n'

registration_path = root / "pages" / "registration.html"

registration_html = registration_path.read_text(
    encoding="utf-8"
)

start = "<!-- OPTIONS_START -->"
end = "<!-- OPTIONS_END -->"

if start in registration_html and end in registration_html:

    before = registration_html.split(start, 1)[0]
    after = registration_html.split(end, 1)[1]

    registration_html = (
        before + start + "\n" + options + end + after
    )

    registration_path.write_text(
        registration_html,
        encoding="utf-8"
    )

    print("Registration dropdown updated successfully!")

else:
    print("Registration markers not found!")
cursor.close()
mydb.close()
