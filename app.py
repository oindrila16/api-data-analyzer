import streamlit as st
import time
import pandas as pd

from login import get_authenticator
from api.weather import get_weather
from api.crypto import get_crypto
from utils.analysis import crypto_df
from db import save_crypto, get_crypto_history
from utils.email_sender import send_email

# RENDER AUTHENTICATOR WIDGET
authenticator = get_authenticator()
authenticator.login(location="main")

if st.session_state.get("authentication_status"):
    # Logged in successfully
    st.sidebar.write(f"Logged in as **{st.session_state['name']}**")
    authenticator.logout("Logout", "sidebar")

    st.title("Multi-API Data Analyzer")

    # SIDEBAR FILTERS
    st.sidebar.header("Filters")
    city = st.sidebar.text_input("Enter City", "Dhaka")
    coins = st.sidebar.multiselect(
        "Select Cryptocurrencies",
        ["bitcoin", "ethereum", "solana", "dogecoin"],
        default=["bitcoin", "ethereum"]
    )

    # WEATHER SECTION
    st.header("Weather Data")
    weather = get_weather(city)

    if not weather:
        st.warning("No weather data received")
    elif "error" in weather:
        st.error(f"Weather API Error: {weather['error']}")
    elif weather.get("main") and weather.get("weather"):
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Temperature", f"{weather['main']['temp']} °C")
        with col2:
            st.metric("Humidity", f"{weather['main']['humidity']} %")
        with col3:
            st.metric("Condition", weather["weather"][0]["description"].capitalize())
    else:
        st.warning("No valid weather data received")

    # CRYPTO SECTION
    st.header("Crypto Data")
    crypto_data = get_crypto(coins)

    if isinstance(crypto_data, dict) and "error" in crypto_data:
        st.error(f"Crypto API Error: {crypto_data['error']}")
    elif not crypto_data:
        st.info("Please select one or more cryptocurrencies from the sidebar.")
    else:
        df = crypto_df(crypto_data)
        st.dataframe(df)
        st.bar_chart(df.set_index("name")["current_price"])

    # SAVE TO DATABASE 
    st.header("Save Data")
    if st.button("Save Current Crypto Data"):
        if isinstance(crypto_data, list) and len(crypto_data) > 0:
            saved_count = 0
            for coin in crypto_data:
                if "name" in coin and "current_price" in coin:
                    save_crypto(coin["name"], coin["current_price"])
                    saved_count += 1
            if saved_count > 0:
                st.success(f"Saved {saved_count} coins successfully!")
                st.rerun()
            else:
                st.warning("No valid coins to save.")
        else:
            st.error("No valid crypto data available to save.")

    # DATABASE HISTORY
    st.header("Stored Crypto History")
    history = get_crypto_history()

    if history:
        history_df = pd.DataFrame(history, columns=["ID", "Coin Name", "Price (USD)", "Timestamp"])
        st.dataframe(history_df)
    else:
        st.info("No data in database yet.")

    # EMAIL SECTION
    st.header("Email Report System")
    receiver_email = st.text_input("Enter receiver email")

    if st.button("Send Report via Email"):
        if not receiver_email:
            st.error("Please enter a receiver email address.")
        elif "@" not in receiver_email or "." not in receiver_email:
            st.error("Please enter a valid email address.")
        else:
            with st.spinner("Sending report..."):
                subject = "API Data Analyzer Report"
                body = f"""
Hello,

Here is your latest API analysis report.

Weather: {city}
Coins Selected: {coins}

Summary:
- Weather + Crypto data fetched successfully
- Database system active

Regards,
API Data Analyzer
"""
                success, message = send_email(subject, body, receiver_email)
                if success:
                    st.success(message)
                else:
                    st.error(f"Email failed to send: {message}")

    # AUTO REFRESH 
    st.sidebar.write("---")
    st.sidebar.write("Auto refresh every 10 seconds")
    auto_refresh = st.sidebar.toggle("Auto Refresh", value=False)

    if auto_refresh:
        time.sleep(10)
        st.rerun()

elif st.session_state.get("authentication_status") is False:
    st.error("Invalid username or password")
else:
    st.warning("Please enter your login details")