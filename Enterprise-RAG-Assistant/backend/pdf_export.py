from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def export_chat(messages):

    pdf_path = "chat_history.pdf"

    doc = SimpleDocTemplate(pdf_path)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph("<b>Enterprise RAG Chat History</b>", styles["Title"])
    )

    elements.append(
        Paragraph("<br/><br/>", styles["BodyText"])
    )

    for message in messages:

        role = message["role"].capitalize()

        content = message["content"]

        elements.append(
            Paragraph(f"<b>{role}:</b> {content}", styles["BodyText"])
        )

        elements.append(
            Paragraph("<br/>", styles["BodyText"])
        )

    doc.build(elements)

    return pdf_path