# smart-retry

![PyPI](https://img.shields.io/pypi/v/smart-retry)
![Downloads](https://static.pepy.tech/badge/smart-retry)
![License](https://img.shields.io/pypi/l/smart-retry)

Smart, policy-driven API retry framework for Python.

Production-ready retry system with:

✅ Exponential backoff  
✅ Jitter  
✅ Rate-limit awareness (`Retry-After`)  
✅ Method safety (avoid duplicate POST/DELETE)  
✅ Preset retry policies  
✅ Custom overrides  
✅ Hooks / callbacks for metrics & observability  

---

## Installation

```bash
pip install smart-retry
```

---

## Quick Start

```python
import requests
from smart_retry import retry


@retry(retry_status={500}, max_retries=3)
def get_data():
    return requests.get("https://example.com")


response = get_data()
print(response.status_code)
```

---

## Preset Policies

```python
@retry(policy="default")
```

Available:
- default  
- safe  
- aggressive  

---

## Custom Rules

```python
@retry(
    retry_status={409, 429},
    max_retries=5
)
```

---

## Method Aware Safety

By default retries only safe methods:

```
GET, HEAD, OPTIONS
```

Override:

```python
@retry(allowed_methods={"GET", "PUT"})
```

---

## Hooks

```python
def on_retry(info):
    print("retrying", info)


def on_failure(info):
    print("failed", info)


@retry(on_retry=on_retry, on_failure=on_failure)
def call():
    return requests.get("https://example.com")
```

---

## Author

Mohammed Abraruddin