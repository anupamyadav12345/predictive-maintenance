
import os
import time
import requests

last_alert_time = 0
COOLDOWN_SECONDS = 300  # 5 minutes

def send_alert(probability, sensor_readings):
    global last_alert_time

    current_time = time.time()

    if current_time - last_alert_time < COOLDOWN_SECONDS:
        print("Alert skipped: cooldown active.")
        return

    webhook_url = os.getenv("ALERT_WEBHOOK_URL")

    if not webhook_url:
        print("Alert triggered, but webhook URL is not configured.")
        last_alert_time = current_time
        return

    message = {
        "text": (
            f"⚠️ MACHINE FAILURE ALERT!\n"
            f"Failure Probability: {probability:.2%}\n"
            f"Sensor Readings: {sensor_readings}"
        )
    }

    try:
        response = requests.post(
            webhook_url,
            json=message,
            timeout=5
        )
        response.raise_for_status()

        last_alert_time = current_time
        print("Alert notification sent successfully.")

    except requests.RequestException as error:
        print(f"Failed to send alert: {error}")
