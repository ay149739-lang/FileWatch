from flask import Flask

import report

app = Flask(__name__)


@app.route("/")
def home():
    events = report.parse_log()
    total = report.counts(events)
    rows = ""
    for e in events:
        rows += "<tr><td>" + e["file"] + "</td><td>" + e["type"] + "</td><td>" + e["time"] + "</td></tr>\n"
    html = "<h1>FileWatch Dashboard</h1>"
    html += "<p>Added: " + str(total.get("added", 0)) + " | Modified: " + str(total.get("modified", 0)) + " | Deleted: " + str(total.get("deleted", 0)) + " | Total: " + str(len(events)) + "</p>"
    html += "<h2>Latest changes</h2>"
    html += "<table border='1'><tr><th>File</th><th>Change</th><th>Time</th></tr>" + rows + "</table>"
    html += "<h2>Timeline</h2><ul>"
    for e in events:
        html += "<li>" + e["time"] + " - " + e["file"] + " was " + e["type"] + "</li>"
    html += "</ul>"
    return html


if __name__ == "__main__":
    app.run(debug=True)
