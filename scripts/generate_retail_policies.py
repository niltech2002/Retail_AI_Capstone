from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak,
)
 
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.colors import HexColor
 
from policies import *
 
styles = getSampleStyleSheet()
 
title_style = styles["Heading1"]
title_style.alignment = TA_CENTER
title_style.textColor = HexColor("#003366")
 
heading_style = styles["Heading2"]
heading_style.textColor = HexColor("#0055A5")
 
body_style = styles["BodyText"]
body_style.leading = 20
 
doc = SimpleDocTemplate(
    "data/Retail_Policies.pdf"
)
 
story = []
 
# ===========================================
# TITLE
# ===========================================
 
story.append(
    Paragraph(
        "Retail AI Assistant<br/>Complete Retail Policy Guide",
        title_style,
    )
)
 
story.append(Spacer(1,20))
 
story.append(
    Paragraph(
        """
This document contains the official policies,
customer guidelines,
shopping policies,
security information,
payment policies,
privacy policies,
AI recommendation guidelines,
shipping information
and customer support documentation
for the Retail AI Assistant platform.
""",
        body_style,
    )
)
 
story.append(PageBreak())

# =====================================================
# COMPANY OVERVIEW
# =====================================================
 
sections = [
 
("Company Overview", COMPANY_OVERVIEW),
 
("Shipping Policy", SHIPPING_POLICY),
 
("Delivery Policy", DELIVERY_POLICY),
 
("Warranty Policy", WARRANTY_POLICY),
 
("Return Policy", RETURN_POLICY),
 
("Refund Policy", REFUND_POLICY),
 
("Exchange Policy", EXCHANGE_POLICY),
 
("Cancellation Policy", CANCELLATION_POLICY),
 
("Payment Policy", PAYMENT_POLICY),
 
("Privacy Policy", PRIVACY_POLICY),
 
("Customer Support Policy", CUSTOMER_SUPPORT_POLICY),
 
("Security Policy", SECURITY_POLICY),
 
("Product Authenticity Policy", PRODUCT_AUTHENTICITY_POLICY),
 
("AI Recommendation Policy", AI_RECOMMENDATION_POLICY),
 
]
 
for heading, content in sections:
 
    story.append(
        Paragraph(
            heading,
            heading_style,
        )
    )
 
    story.append(
        Spacer(1,8)
    )
 
    paragraphs = content.strip().split("\n\n")
 
    for para in paragraphs:
 
        story.append(
            Paragraph(
                para.replace("\n","<br/>"),
                body_style,
            )
        )
 
        story.append(
            Spacer(1,8)
        )
 
    story.append(PageBreak())
 
 
# =====================================================
# POLICY FAQ
# =====================================================
 
story.append(
    Paragraph(
        "Frequently Asked Questions",
        title_style,
    )
)
 
story.append(
    Spacer(1,20)
)
 
question_no = 1
 
for category, questions in FAQ_TOPICS.items():
 
    story.append(
        Paragraph(
            category,
            heading_style,
        )
    )
 
    story.append(
        Spacer(1,10)
    )
 
    for question in questions:
 
        story.append(
            Paragraph(
                f"<b>Q{question_no}. {question}</b>",
                body_style,
            )
        )
 
        story.append(
            Paragraph(
                FAQ_ANSWER,
                body_style,
            )
        )
 
        story.append(
            Spacer(1,10)
        )
 
        question_no += 1
 
    story.append(PageBreak())
 
 
# =====================================================
# APPENDIX
# =====================================================
 
story.append(
    Paragraph(
        "Appendix",
        title_style,
    )
)
 
appendix = """
 
Retail AI Assistant continuously improves its policies,
customer experience and AI capabilities.
 
Policy updates may occur periodically.
 
Customers are encouraged to review the latest policy
documentation available on the official website.
 
This document is intended for educational and demonstration
purposes as part of the Retail AI Assistant Capstone Project.
 
"""
 
story.append(
    Paragraph(
        appendix,
        body_style,
    )
)
 
story.append(
    Spacer(1,20)
)
 
doc.build(story)
print("Retail_Policies.pdf generated successfully.")