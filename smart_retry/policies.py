DEFAULT_POLICIES = {
    "default": {
        "retry_status": {429, 500, 502, 503, 504},
        "max_retries": 3,
    },
    "aggressive": {
        "retry_status": {409, 425, 429, 500, 502, 503, 504},
        "max_retries": 5,
    },
    "safe": {
        "retry_status": {429, 503},
        "max_retries": 2,
    },
}
