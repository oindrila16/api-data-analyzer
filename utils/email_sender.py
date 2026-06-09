import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import streamlit as st

def send_email(subject, body, receiver_email):
    try:
        sender_email = st.secrets.get("EMAIL_ADDRESS")
        app_password = st.secrets.get("EMAIL_APP_PASSWORD")

        if not sender_email or not app_password:
            return False, "Email sender credentials (EMAIL_ADDRESS/EMAIL_APP_PASSWORD) not configured in secrets."

        # Email setup
        msg = MIMEMultipart()
        msg["From"] = sender_email
        msg["To"] = receiver_email
        msg["Subject"] = subject

        msg.attach(MIMEText(body, "plain"))

        # Gmail SMTP server
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()

        server.login(sender_email, app_password)
        server.sendmail(sender_email, receiver_email, msg.as_string())
        server.quit()

        return True, "Email sent successfully"

    except Exception as e:
        return False, str(e)