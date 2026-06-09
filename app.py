from flask import (
    Flask,
    render_template,
    request,
    send_file
)

from qr_scanner import scan_qr
from url_analyzer import analyze_url

from ai_detector import predict_url

from database import (
    init_db,
    save_scan,
    get_scans
)

from pdf_generator import generate_report

import os

app = Flask(__name__)

# ==========================
# CONFIG
# ==========================

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)

# Create database
init_db()

# Store latest scan
last_scan = {}

# ==========================
# HOME PAGE
# ==========================

@app.route("/")
def home():

    return render_template(
        "index.html"
    )

# ==========================
# QR SCAN
# ==========================

@app.route(
    "/scan",
    methods=["POST"]
)
def scan():

    file = request.files.get(
        "qrfile"
    )

    if not file:
        return "No file uploaded"

    if file.filename == "":
        return "No file selected"

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(filepath)

    qr_data = scan_qr(filepath)

    if not qr_data:

        return render_template(
            "result.html",
            url="No QR Found",
            status="ERROR ❌",
            score=0,
            confidence=0,
            reasons=[
                "No QR Code Detected"
            ],
            image_path=filepath.replace(
                "\\",
                "/"
            )
        )

    # ==========================
    # RULE-BASED ANALYSIS
    # ==========================

    rule_result = analyze_url(
        qr_data
    )

    # ==========================
    # AI ANALYSIS
    # ==========================

    ai_result = predict_url(
        qr_data
    )

    result = {
        "score": rule_result["score"],
        "status": ai_result["status"],
        "confidence": ai_result["confidence"],
        "reasons": rule_result["reasons"]
    }

    # Save latest scan

    global last_scan

    last_scan = {
        "url": qr_data,
        "score": result["score"],
        "status": result["status"],
        "reasons": result["reasons"]
    }

    # Save to database

    save_scan(
        qr_data,
        result["score"],
        result["status"]
    )

    return render_template(
        "result.html",
        url=qr_data,
        status=result["status"],
        score=result["score"],
        confidence=result["confidence"],
        reasons=result["reasons"],
        image_path=filepath.replace(
            "\\",
            "/"
        )
    )

# ==========================
# HISTORY PAGE
# ==========================

@app.route("/history")
def history():

    scans = get_scans()

    return render_template(
        "history.html",
        scans=scans
    )

# ==========================
# PDF REPORT
# ==========================

@app.route("/download-report")
def download_report():

    global last_scan

    if not last_scan:

        return """
        <h2>No Scan Available</h2>
        <p>Please scan a QR code first.</p>
        <a href='/'>Go Back</a>
        """

    filename = "report.pdf"

    generate_report(
        filename,
        last_scan["url"],
        last_scan["score"],
        last_scan["status"],
        last_scan["reasons"]
    )

    return send_file(
        filename,
        as_attachment=True
    )

# ==========================
# RUN APP
# ==========================

if __name__ == "__main__":

    app.run(
        debug=True
    )