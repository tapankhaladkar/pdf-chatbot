"""Write data/sample.pdf, the guide for an invented bicycle repair shop."""
from datetime import datetime, timezone
from pathlib import Path

from fpdf import FPDF

OUTPUT = Path(__file__).resolve().parents[1] / "data" / "sample.pdf"

PAGES = [
    (
        "Harbour Lane Bicycle Repairs: Visiting Us",
        [
            "Harbour Lane Bicycle Repairs is a small independent workshop in Bristol. "
            "This business is fictional and every detail in this guide was invented for a "
            "software demonstration. We repair and service everyday bicycles, including "
            "road bikes, hybrids, mountain bikes, folding bikes, cargo bikes and "
            "children's bikes.",
            "Opening hours. The workshop is open Tuesday to Friday from 08:30 to 17:30, "
            "and on Saturday from 09:00 to 15:00. We are closed on Sunday and Monday. We "
            "are also closed on public holidays in England. The last time to drop off a "
            "bicycle is thirty minutes before closing.",
            "Where to find us. The workshop is at 14 Harbour Lane, Bristol, beside the old "
            "boat yard. It is about a ten minute walk from Temple Meads station. There are "
            "six bicycle racks outside the front door. We do not have a car park, but "
            "there is a pay and display car park two streets away. The entrance has a "
            "level threshold and is wide enough for a cargo bike or a wheelchair.",
            "Contacting us. Email hello@harbourlane.example or telephone 0117 496 0123 "
            "during opening hours. We aim to reply to email within two working days. "
            "Please include the make of your bicycle and a short description of the "
            "problem. A photograph often helps us give a better estimate.",
            "Booking. You can book a service by email or telephone, or by calling in. "
            "Walk-in visitors are welcome for small jobs such as a puncture or a cable "
            "adjustment, which we try to complete while you wait. Larger jobs need a "
            "booking. During spring and early summer the waiting time for a full service "
            "is usually about one week.",
        ],
    ),
    (
        "Services and Prices",
        [
            "All prices are in pounds sterling and include labour and tax. Parts are "
            "charged separately unless a price says that they are included. We always ask "
            "before fitting a part that costs more than GBP 20.",
            "Safety check, GBP 25. We check the brakes, gears, tyres, wheels, headset and "
            "bottom bracket, and tell you what needs attention. The safety check takes "
            "about twenty minutes.",
            "Basic service, GBP 55. This includes the safety check, brake and gear "
            "adjustment, chain cleaning and lubrication, and tyre inflation. It is "
            "suitable for a bicycle that is ridden regularly and has no major faults.",
            "Full service, GBP 110. This includes the basic service, a deep clean of the "
            "drivetrain, wheel truing, checking of all bearings and replacement of brake "
            "cables where needed. Standard brake cables are included in the price.",
            "Puncture repair, GBP 12 for one wheel, including a new inner tube. Wheels "
            "with hub gears or hub motors cost GBP 18 because they take longer to remove.",
            "Wheel truing, from GBP 18. Brake bleeding for hydraulic brakes, GBP 30 for "
            "each brake. New chain fitting, GBP 10 labour plus the cost of the chain.",
            "Electric bicycles. We service the mechanical parts of electric bicycles at "
            "the same prices plus a GBP 15 handling charge. We do not open, repair or "
            "replace batteries, motors or electrical controllers. Please take those to "
            "the manufacturer or an authorised dealer.",
            "What we do not do. We do not repaint frames, weld or repair cracked carbon, "
            "and we do not sell new bicycles.",
        ],
    ),
    (
        "Warranty, Collection and Cancellations",
        [
            "Warranty on our work. Our labour is guaranteed for ninety days from the date "
            "of collection. If a fault returns because of our work, bring the bicycle back "
            "and we will put it right at no charge. The guarantee does not cover crash "
            "damage, normal wear such as worn brake pads or tyres, or repairs altered by "
            "somebody else. Parts carry the manufacturer's own warranty.",
            "Collection. We send a text message or email when your bicycle is ready. "
            "Please collect it within fourteen days. After fourteen days we charge GBP 3 "
            "per day for storage. If a bicycle is not collected within ninety days and we "
            "cannot reach you, we may donate it to a local cycling charity. Bring the "
            "ticket we gave you at drop-off, or proof of identity.",
            "Pick-up and delivery. We can collect and return bicycles within five "
            "kilometres of the workshop for GBP 15 each way. This service runs on "
            "Wednesday and Friday afternoons and must be booked in advance.",
            "Cancellations. Please tell us at least twenty-four hours before a booked "
            "service if you cannot attend. A late cancellation or missed booking may be "
            "charged GBP 10. There is no charge if you cancel in good time.",
            "Payment. Payment is due when you collect your bicycle. We accept debit cards, "
            "credit cards, contactless phone payments and cash. We do not accept cheques "
            "and we do not offer instalment plans.",
            "Complaints. If you are unhappy with anything, please tell us within fourteen "
            "days. Email hello@harbourlane.example with your ticket number and we will "
            "reply within five working days.",
        ],
    ),
]


def build(output: Path = OUTPUT) -> Path:
    pdf = FPDF(format="A4")
    # A fixed date keeps the file identical each time it is regenerated.
    pdf.set_creation_date(datetime(2026, 12, 8, tzinfo=timezone.utc))
    pdf.set_margins(20, 20)
    for title, paragraphs in PAGES:
        pdf.add_page()
        pdf.set_font("Helvetica", "B", 15)
        pdf.multi_cell(0, 8, title, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(3)
        pdf.set_font("Helvetica", size=11)
        for paragraph in paragraphs:
            pdf.multi_cell(0, 5.5, paragraph, new_x="LMARGIN", new_y="NEXT")
            pdf.ln(2)
    output.parent.mkdir(parents=True, exist_ok=True)
    pdf.output(str(output))
    return output


if __name__ == "__main__":
    print(f"Wrote {build()}")
