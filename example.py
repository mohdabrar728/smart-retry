import requests
from smart_retry import retry


def retry_hook(data):
    print("RETRY HOOK:", data)


def fail_hook(data):
    print("FAIL HOOK:", data)


@retry(
    retry_status={500},
    max_retries=3,
    on_retry=retry_hook,
    on_failure=fail_hook,
)
def call():
    print("calling API")
    return requests.get("https://postman-echo.com/status/500")


resp = call()
print("final:", resp.status_code)
