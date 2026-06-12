from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf(path, transactions):

    print("PDF FUNCTION CALLED")
    print("TRANSACTIONS:", transactions.count())

    document = SimpleDocTemplate(path)

    style = getSampleStyleSheet()

    content = []

    content.append(Paragraph("Financial Report", style['Title']))
    content.append(Spacer(1, 20))

    for transaction in transactions:

        content.append(Paragraph(
            f"Description: {transaction.description}",
            style['BodyText']
        ))

        content.append(Paragraph(
            f"Amount: {transaction.amount}",
            style['BodyText']
        ))

        content.append(Paragraph(
            f"Category: {transaction.category.name}",
            style['BodyText']
        ))

        content.append(Spacer(1, 10))

    document.build(content)

    return path