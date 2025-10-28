from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import os
from datetime import datetime

def generate_invoice_pdf(invoice, customer):
    """Generate a professional invoice PDF file and return its path."""

    # Create 'invoices' folder if it doesn't exist
    os.makedirs("invoices", exist_ok=True)

    # Define PDF file path
    filename = f"invoices/invoice_{invoice.invoice_number}.pdf"

    # Initialize document
    doc = SimpleDocTemplate(filename, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    # Title
    elements.append(Paragraph("<b>Invoice</b>", styles["Title"]))
    elements.append(Spacer(1, 12))

    # Customer Details
    customer_info = f"""
    <b>Customer Name:</b> {customer.name}<br/>
    <b>Email:</b> {customer.email}<br/>
    <b>Phone:</b> {customer.phone}<br/>
    <b>Address:</b> {customer.address}<br/>
    """
    elements.append(Paragraph(customer_info, styles["Normal"]))
    elements.append(Spacer(1, 12))

    # Invoice Details
    invoice_info = [
        ["Invoice Number", invoice.invoice_number],
        ["Amount", f"₹{invoice.amount}"],
        ["Order ID", str(invoice.order_id)],
        ["Generated Date", invoice.generated_date.strftime("%Y-%m-%d %H:%M:%S")],
    ]

    table = Table(invoice_info, colWidths=[2 * inch, 4 * inch])
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
        ("ALIGN", (0, 0), (-1, -1), "LEFT"),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 12),
        ("BACKGROUND", (0, 1), (-1, -1), colors.beige),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
    ]))
    elements.append(table)
    elements.append(Spacer(1, 24))

    # Footer
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    footer = f"<b>Generated on:</b> {current_time}<br/><b>Thank you for your business!</b>"
    elements.append(Paragraph(footer, styles["Italic"]))

    # Build PDF
    doc.build(elements)
    return filename
