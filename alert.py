import smtplib
import streamlit as st

def send_email(value, receivers):
    try:
        sender = st.secrets["EMAIL_SENDER"]
        password = st.secrets["EMAIL_PASSWORD"]

        if isinstance(receivers, str):
            receivers = [receivers]

        message = f"""Subject: Air Quality Alert

AIR QUALITY ALERT

PM2.5 Level: {value}

The air quality has crossed the safe limit.

Health Advice:
- Avoid outdoor activities
- Wear a mask
- Keep windows closed
- Sensitive people should stay indoors

Stay safe.
"""

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender, password)
        server.sendmail(sender, receivers, message)
        server.quit()

        return True

    except Exception as e:
        print("Error:", e)
        return False