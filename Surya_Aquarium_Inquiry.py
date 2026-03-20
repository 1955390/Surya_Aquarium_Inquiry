import streamlit as st
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from PIL import Image
import os

# ---------------------------- EMAIL CONFIGURATION ----------------------------
GMAIL_SENDER = "sscwallahtec966@gmail.com"
GMAIL_APP_PASSWORD = "byqasipohrtqjlvf"
OWNER_EMAIL = "sscwallahtec966@gmail.com"
DISPLAY_NAME = "Surya Aquarium"

# ---------------------------- BUSINESS INFO ----------------------------
BUSINESS_ADDRESS = "1/257, Vastu Khand, Gomti Nagar, Lucknow, Uttar Pradesh 226010"
BUSINESS_HOURS = "8:00 AM – 10:30 PM (All 7 Days)"
CONTACT_1 = "+91 7571885566"
CONTACT_2 = "+91 9721885566"

# ---------------------------- IMAGE PATHS (CHANGE HERE) ----------------------------
image_paths = [
    "hg.jpg",
    "r.jpg",
    "klsdf.jpg",
    "mlkd.jpg",
    "jknds.jpg",
    "foodfish.jpg",
    "kjd.jpg",
    "fsd.jpg",
    "jkh.jpg",
    "im.jpg",
    "img2.jpg",
    "download.jpg",
    "Fishfood.jpg",
    "jhjd.jpg",
]

# ---------------------------- PAGE SETUP ----------------------------
st.set_page_config(page_title="Surya Aquarium", layout="wide")

# ---------------------------- LAYOUT (3 COLUMN) ----------------------------
left, center, right = st.columns([1,3,1])

# ---------------------------- LEFT IMAGES ----------------------------
with left:
    for img_path in image_paths[:7]:
        if os.path.exists(img_path):
            img = Image.open(img_path)
            st.image(img, width=200)  # Recommended size

# ---------------------------- CENTER CONTENT ----------------------------
with center:
    st.markdown("""
        <h1 style='text-align:center;color:#0A5F38;'>🐠 Surya Aquarium</h1>
        <h4 style='text-align:center;'>Premium Fish & Aquarium Services</h4>
    """, unsafe_allow_html=True)

    st.markdown("""
<div style="
    background-color:#e6f4ea;
    padding:15px;
    border-radius:10px;
    border-left:6px solid #0A5F38;
    font-size:18px;
    font-weight:bold;
    color:#0A5F38;
    text-align:center;
">
📋 Fill your requirement below 📞 Our team will contact you shortly.
</div>
""", unsafe_allow_html=True)

    # ---------------------------- FORM ----------------------------
    with st.form("customer_form"):
        st.subheader("👤 Customer Details")
        name = st.text_input("Full Name *")
        phone = st.text_input("Mobile Number *")
        customer_email = st.text_input("Email Address *")
        address = st.text_area("Address")

        st.subheader("🐟 Fish Requirements")
        fish_type = st.selectbox("Select Fish Type", ["Goldfish", "Guppy", "Betta", "Oscar", "Arowana", "Other"])
        quantity = st.number_input("Quantity", min_value=1, step=1)

        st.subheader("🏠 Aquarium Setup")
        aquarium_size = st.selectbox("Aquarium Size", ["Small", "Medium", "Large"])
        accessories = st.multiselect("Required Accessories", [
            "Filter", "Air Pump", "LED Light", "Heater", "Gravel", "Plants"
        ])

        query = st.text_area("Additional Requirements / Message")

        submit = st.form_submit_button("🚀 Submit Request")

# ---------------------------- RIGHT IMAGES ----------------------------
with right:
    for img_path in image_paths[7:]:
        if os.path.exists(img_path):
            img = Image.open(img_path)
            st.image(img, width=200)

# ---------------------------- EMAIL FUNCTION ----------------------------
def send_email(subject, body, to_email):
    try:
        msg = MIMEMultipart()
        msg['From'] = f"{DISPLAY_NAME} <{GMAIL_SENDER}>"
        msg['To'] = to_email
        msg['Subject'] = subject

        msg.attach(MIMEText(body, 'plain'))

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(GMAIL_SENDER, GMAIL_APP_PASSWORD)
        server.sendmail(GMAIL_SENDER, to_email, msg.as_string())
        server.quit()
        return True
    except Exception as e:
        return str(e)

# ---------------------------- SUBMIT ----------------------------
if submit:
    if name and phone and customer_email:
        date_time = datetime.now().strftime("%d %B %Y, %I:%M %p")

        owner_message = f"""
🐠 New Customer Inquiry - Surya Aquarium

👤 Name: {name}

📞 Phone: {phone}

📧 Email: {customer_email}

📍 Address: {address}

🐟 Fish Type: {fish_type}

🔢 Quantity: {quantity}

🏠 Aquarium Size: {aquarium_size}

🧰 Accessories: {', '.join(accessories)}

📝 Message:
{query}

Time: {date_time}
        """

        customer_message = f"""
Dear {name} Ji,

✅ Your request has been successfully received.

-------------------------
📋 YOUR SUBMITTED DETAILS
--------------------------

👤 Name: {name}

📞 Phone: {phone}

📧 Email: {customer_email}

📍 Address: {address}

🐟 Fish Type: {fish_type}

🔢 Quantity: {quantity}

🏠 Aquarium Size: {aquarium_size}

🧰 Accessories: {', '.join(accessories)}

📝 Message:
{query}

-------------------------------------

⏰ Submitted On: {date_time}

📞 Our team will contact you shortly.

-------------------------------------
🐠 Surya Aquarium:

📍 Address: {BUSINESS_ADDRESS}

⏰ Time: {BUSINESS_HOURS}

📞 Contact: {CONTACT_1} | {CONTACT_2}

🙏 Thank you for trusting us!
"""

        o = send_email("New Customer Request", owner_message, OWNER_EMAIL)
        
        c = send_email("Surya Aquarium | Confirmation", customer_message, customer_email)

        if o == True and c == True:
            st.success("✅ Request submitted successfully!")
        else:
            st.error(f"Error: {o} | {c}")
    else:
        st.warning("⚠️ Please fill all required fields")

# ---------------------------- FOOTER ----------------------------
st.markdown("---")
st.markdown(f"📍 Address: {BUSINESS_ADDRESS}")
st.markdown(f"⏰ Time: {BUSINESS_HOURS}")
st.markdown(f"📞 Contact: {CONTACT_1} | {CONTACT_2}")
