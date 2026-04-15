import requests

class SimClient:
    def __init__(self, base_url):
        self.url = base_url

    def set_battery(self, level: int):
        return requests.post(f"{self.url}/sim/battery", json={"level": level})

    def trigger_engine_failure(self):
        return requests.post(f"{self.url}/sim/fail_engine")