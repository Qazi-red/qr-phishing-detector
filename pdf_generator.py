from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet


def generate_report(
    filename,
    url,
    score,
    status,
    reasons
):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "AI QR Phishing Detection Report",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 20))

    content.append(
        Paragraph(
            f"<b>URL:</b> {url}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"<b>Risk Score:</b> {score}/100",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"<b>Status:</b> {status}",
            styles["BodyText"]
        )
    )

    content.append(Spacer(1, 15))

    content.append(
        Paragraph(
            "<b>Threat Indicators</b>",
            styles["Heading2"]
        )
    )

    for reason in reasons:

        content.append(
            Paragraph(
                f"• {reason}",
                styles["BodyText"]
            )
        )

    doc.build(content)