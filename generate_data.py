from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import os
 
styles = getSampleStyleSheet()
 
os.makedirs("data", exist_ok=True)
 
documents = {
    "Retail_FAQ_Guide.pdf": [
        "Retail AI Assistant - Frequently Asked Questions",
        "Q: How do I choose the right product?",
        "A: Compare ratings, reviews, price, features and specifications.",
        "",
        "Q: How are recommendations generated?",
        "A: Recommendations are based on customer preferences, product ratings, popularity and similarity.",
        "",
        "Q: Can I compare products?",
        "A: Yes. The Product Comparison page compares price, ratings and specifications.",
        "",
        "Q: Are reviews verified?",
        "A: Verified purchase reviews are marked accordingly."
    ],
 
    "Buying_Guide.pdf": [
        "Buying Guide",
        "• Smartphones: Check processor, battery, camera, RAM and storage.",
        "• Laptops: Consider CPU, RAM, SSD, display and battery life.",
        "• Headphones: Compare sound quality, ANC and battery backup.",
        "• TVs: Look at display technology, refresh rate and HDR support.",
        "• Smartwatches: Compare health tracking, battery and compatibility.",
        "• Cameras: Compare sensor size, autofocus and lens options.",
        "• Shoes: Check size, comfort, material and durability."
    ],
 
    "Shipping_Policy.pdf": [
        "Shipping Policy",
        "Orders are processed within 24 hours.",
        "Standard delivery: 3-7 business days.",
        "Express delivery: 1-2 business days.",
        "Tracking ID is shared after dispatch.",
        "Free shipping is available above ₹999."
    ],
 
    "Return_Policy.pdf": [
        "Return Policy",
        "Products can be returned within 7 days.",
        "Items must be unused and in original packaging.",
        "Refunds are processed within 5-7 working days.",
        "Some categories may not be eligible for return."
    ],
 
    "Warranty_Policy.pdf": [
        "Warranty Policy",
        "Most electronics include a 1-year manufacturer warranty.",
        "Physical damage is not covered.",
        "Warranty claims require proof of purchase.",
        "Contact customer support for warranty assistance."
    ]
}
 
for filename, lines in documents.items():
    pdf = SimpleDocTemplate(f"data/{filename}")
    story = []
 
    for line in lines:
        story.append(Paragraph(line, styles["BodyText"]))
 
    pdf.build(story)
 
print("All PDF documents generated successfully!")