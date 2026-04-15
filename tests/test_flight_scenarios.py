import time
import pytest

def test_emergency_landing_on_low_battery(sim, gs, config):
    """
    Scenario:
    1. Sim triggers low battery.
    2. Ground station must receive 'CRITICAL_BATTERY' alert.
    """
    # 1. Action: Trigger failure in Simulator
    sim.set_battery(level=5)
    
    # 2. Observation: Poll Ground Station for the expected message
    found = False
    timeout = config['ground_station']['timeout_seconds']
    start_time = time.time()

    while time.time() - start_time < timeout:
        alerts = gs.get_latest_alerts()
        # Check if 'LOW_BATTERY_FATAL' is in any of the received messages
        if any(a['code'] == "LOW_BATTERY_FATAL" for a in alerts):
            found = True
            break
        time.sleep(1) # Wait 1 second before checking again

    assert found, f"Ground Station did not receive alert within {timeout}s"