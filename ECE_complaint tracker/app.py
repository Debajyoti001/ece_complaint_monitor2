
from flask import Flask, jsonify, request, render_template
from database import (
    initialize_database,
    get_all_complaints,
    update_complaint_status
)

app = Flask(__name__)


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# API 1: Get all complaints
@app.route("/api/complaints", methods=["GET"])
def get_complaints():

    complaints = get_all_complaints()

    return jsonify(complaints)


# API 2: Update complaint status
@app.route("/api/update-status", methods=["POST"])
def update_status():

    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "Invalid JSON data"}), 400

    complaint_id = data.get("id")
    status = data.get("status")

    if not complaint_id or status not in ["Resolved", "Unresolved"]:
        return jsonify({"error": "Invalid complaint ID or status"}), 400

    updated = update_complaint_status(complaint_id, status)

    if updated == 0:
        return jsonify({"error": "Complaint not found"}), 404

    return jsonify({
        "message": "Complaint status updated successfully"
    })


if __name__ == "__main__":

    initialize_database()

    app.run(debug=True)
