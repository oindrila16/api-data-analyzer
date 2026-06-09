import streamlit as st
import streamlit_authenticator as stauth

def get_authenticator():
    # USER CREDENTIALS (demo)
    credentials = {
        "usernames": {
            "admin": {
                "name": "Admin User",
                "password": "1234"  # Plain text, auto_hash will hash it on Authenticate initialization
            }
        }
    }

    return stauth.Authenticate(
        credentials=credentials,
        cookie_name="api_dashboard_cookie",
        cookie_key="secret_key_123",
        cookie_expiry_days=1,
        auto_hash=True
    )