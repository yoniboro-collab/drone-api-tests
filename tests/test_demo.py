import time
import pytest
import requests

def test_emergency_alert_workflow(config):
    sim_url = config['simulator']['base_url']
    gs_url = config['ground_station']['base_url']

    print(f"\n[STEP 1] Triggering Critical Battery (5%) at {sim_url}")
    requests.post(f"{sim_url}/sim/battery", json={"level": 5})

    print("[STEP 2] Polling Ground Station for Safety Alert...")
    found = False
    for _ in range(5):
        alerts = requests.get(f"{gs_url}/api/v1/alerts").json()
        if any(a['code'] == "LOW_BATTERY_FATAL" for a in alerts):
            found = True
            print("[SUCCESS] Alert 'LOW_BATTERY_FATAL' Detected!")
            break
        time.sleep(1)

    assert found