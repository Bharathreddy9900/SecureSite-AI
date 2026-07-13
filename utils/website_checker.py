import requests
import time
import socket


def check_website(url):

    try:
        start = time.time()

        response = requests.get(url, timeout=5)

        end = time.time()

        hostname = url.replace("https://", "").replace("http://", "").split("/")[0]

        ip = socket.gethostbyname(hostname)

        https = url.startswith("https://")

        score = 100

        if not https:
            score -= 40

        if response.status_code != 200:
            score -= 20

        response_time = round((end - start) * 1000, 2)

        if response_time > 1000:
            score -= 10

        if score >= 90:
            risk = "Low 🟢"
        elif score >= 70:
            risk = "Medium 🟡"
        else:
            risk = "High 🔴"

        return {
            "status": "Online",
            "status_code": response.status_code,
            "response_time": response_time,
            "ip": ip,
            "https": "Enabled" if https else "Disabled",
            "score": score,
            "risk": risk
        }

    except:

        return {
            "status": "Offline",
            "status_code": "N/A",
            "response_time": "N/A",
            "ip": "Not Found",
            "https": "Unknown",
            "score": 0,
            "risk": "High 🔴"
        }