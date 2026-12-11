import json
from urllib import request

STATUS_URL = " https://api.npoint.io/2f8efa0bf90eb668d76a"


def risk_to_signal(risk_level: str) -> str:
    level = (risk_level or "").strip().lower()

    # উচ্চ ঝুঁকি (HIGH)
    if (
        "high" in level
        or "উচ্চ" in level
        or "uccho" in level
        or "উঁচু" in level
        or "তীব্র" in level
    ):
        return "H"

    # মাঝারি ঝুঁকি (MODERATE)
    if (
        "moderate" in level
        or "medium" in level
        or "মাঝারি" in level
        or "majhari" in level
        or "মধ্যম" in level
    ):
        return "M"

    # প্রাথমিক স্তর / কম ঝুঁকি (LOW)
    return "L"


def push_hardware_signal(risk_level: str) -> str:
    sig = risk_to_signal(risk_level)
    req = request.Request(
        STATUS_URL,
        data=json.dumps({"signal": sig}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with request.urlopen(req, timeout=3):
            pass
    except Exception:
        pass
    return sig