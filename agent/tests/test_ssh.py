import os
import pytest
import paramiko
import requests
from datetime import datetime, timedelta

TARGET_HOST = os.getenv('TARGET_SERVER', 'target')
SSH_USER = os.getenv('SSH_USER', 'agentuser')
SSH_PASS = os.getenv('SSH_PASS', 'agentpass')
LOG_MINUTES_AGO = int(os.getenv('LOG_MINUTES_AGO', 5))

@pytest.fixture(scope='module')
def ssh():
    client = None
    try:
        print("Trying to connect to target server")
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        client.connect(hostname=TARGET_HOST, username=SSH_USER, password=SSH_PASS, port=22)
        yield client
    except Exception as e:
        pytest.fail(f"Something is wrong with connection to server: {e}")
    finally:
        if client:
            print("Testing is completed")
            client.close()

def test_server_is_running():
    url = f"http://{TARGET_HOST}/"
    try:
        response = requests.get(url, timeout=5)
        assert response.status_code == 200, f"Web server at {url} returned status code {response.status_code}"
    except Exception as e:
        pytest.fail(f"Something is wrong with connection to server: {e}")

def test_errors_in_logs(ssh):
    current_time = datetime.now()
    times_to_check = []
    for i in range(LOG_MINUTES_AGO + 1):
        check_time = current_time - timedelta(minutes=i)
        times_to_check.append(check_time.strftime('%d/%b/%Y:%H:%M'))

    template = '|'.join(times_to_check)
    print(f"Ищем ошибки в логах за последние {LOG_MINUTES_AGO} минут")
    command_search = f"sudo grep -iE 'error|crit' /var/log/apache2/error.log | grep -E '{template}'"
    stdin, stdout, stderr = ssh.exec_command(command_search)
    errors = stdout.read().decode()

    assert len(errors) == 0, f"There are some errors in logs: {errors}"

def test_index():
    url = f"http://{TARGET_HOST}/"
    try:
        response = requests.get(url, timeout=5)
        assert "Insert your text for target server..." in response.text, "There's no expected text at the page"
    except Exception as e:
        pytest.fail(f"Something is wrong with connection to server: {e}")

def test_non_existent_page():
    url = f"http://{TARGET_HOST}/htt1111"
    try:
        response = requests.get(url, timeout=5)
        assert response.status_code == 404, f"Expected 404 on non-existent page but got {response.status_code}"
    except Exception as e:
        pytest.fail(f"Something is wrong with connection to server: {e}")