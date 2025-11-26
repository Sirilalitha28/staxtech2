import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from django.conf import settings

def generate_certificate_pdf(application):
    """
    Generates a simple PDF certificate for the given application.
    Returns the relative file path (under MEDIA_ROOT).
    """
    certificates_dir = os.path.join(settings.MEDIA_ROOT, "certificates")
    os.makedirs(certificates_dir, exist_ok=True)

    file_name = f"certificate_{application.id}.pdf"
    file_path = os.path.join(certificates_dir, file_name)

    c = canvas.Canvas(file_path, pagesize=A4)
    width, height = A4

    c.setFont("Helvetica-Bold", 24)
    c.drawCentredString(width / 2, height - 100, "Internship Confirmation")

    c.setFont("Helvetica", 14)
    c.drawCentredString(
        width / 2,
        height - 160,
        f"This is to certify that {application.full_name}"
    )
    c.drawCentredString(
        width / 2,
        height - 190,
        "has successfully applied for the internship program."
    )

    c.setFont("Helvetica-Oblique", 12)
    c.drawCentredString(width / 2, height - 230, f"Status: {application.get_status_display()}")

    c.showPage()
    c.save()

    # Return relative path for FileResponse
    return os.path.join("certificates", file_name)
