import requests

class GSApi:
    def __init__(self, base_url):
        self.url = base_url

    def get_latest_alerts(self):
        """Fetches messages sent from drone to ground."""
        response = requests.get(f"{self.url}/api/v1/alerts")
        return response.json() if response.status_code == 200 else []