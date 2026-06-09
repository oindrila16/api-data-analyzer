# Multi-API Data Analyzer

A modern, highly-polished Streamlit dashboard that aggregates real-time meteorological metrics and cryptocurrency valuations. The application features user authentication, a thread-safe local storage engine, visual analytical charts, and an automated SMTP email reporting utility.

---

## Key Features

1. **Secure Access Gate**: Powered by `streamlit-authenticator` v0.4.x, enforcing login via a hashing system (`admin` / `1234`).
2. **Meteorological Dashboard**: Dynamic weather inquiries via OpenWeather API, presenting current temperature, humidity, and atmospheric conditions with sleek visual metrics.
3. **Cryptocurrency Analytics**: Multi-select tracking of crypto assets via CoinGecko API, complete with interactive pricing tables and distribution charts.
4. **Thread-Safe DB History**: Robust SQLite interface managing historical records concurrently using connection-pooling context managers.
5. **SMTP Email Dispatcher**: Integrated reporting system allowing users to broadcast snapshots of active parameters instantly.
6. **Auto-Refresh Core**: Built-in 10-second reload mechanism.

---

## Installation

```bash
pip install -r requirements.txt
```

## Configuration (Secrets)

Create a `.streamlit/secrets.toml` file in the project root containing your API and SMTP keys:

```toml
EMAIL_ADDRESS = "your_email@gmail.com"
EMAIL_APP_PASSWORD = "your_smtp_app_password"
OPENWEATHER_API_KEY = "your_openweather_api_key"
```

## Running the Application

Start the local server using:

```bash
streamlit run app.py
```

- **Default Username**: `admin`
- **Default Password**: `1234`
