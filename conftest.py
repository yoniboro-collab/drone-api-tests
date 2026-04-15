import pytest
import yaml
from clients.simulator_client import SimClient
from clients.ground_station import GSApi
from datetime import datetime

@pytest.fixture(scope="session")
def config():
    with open("configs/staging.yaml", "r") as f:
        return yaml.safe_load(f)

@pytest.fixture(scope="session")
def sim(config):
    return SimClient(config['simulator']['base_url'])

@pytest.fixture(scope="session")
def gs(config):
    return GSApi(config['ground_station']['base_url'])
    
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    # This attaches your prints to the HTML report
    report.description = str(item.function.__doc__)