from reportlab.pdfgen import canvas


def generate_bill(items, total):

    pdf = canvas.Canvas("bills/latest_bill.pdf")

    pdf.drawString(100, 800, "BILL")

    y = 760

    for item in items:

        pdf.drawString(
            100,
            y,
            f"{item[1]} : Rs {item[2]}"
        )

        y -= 20

    pdf.drawString(
        100,
        y - 20,
        f"TOTAL : Rs {total}"
    )

    pdf.save()