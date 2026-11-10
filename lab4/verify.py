"""Check the data move, reads, writes, and a Docker restart."""

import json
import sys
from urllib.error import HTTPError
from urllib.request import Request, urlopen

base = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8080"


def call(path, data=None):
    body = json.dumps(data).encode() if data is not None else None
    request = Request(base + path, data=body, headers={"Content-Type": "application/json"})
    with urlopen(request, timeout=10) as response:
        return json.load(response)


if "--after-restart" in sys.argv:
    students = call("/students")
    assert next(row for row in students if row["name"] == "Amina Yusuf")["score"] == 86
    call("/students", {"name": "Amina Yusuf", "score": 85})
    print("Saved score stayed after restart. Sample score set back to 85.")
else:
    assert call("/health") == {"status": "ok"}
    assert len(call("/students")) == 5
    assert len(call("/inventory")) == 3
    result = call("/summary")
    assert result == {"highest": 94.0, "lowest": 68.0, "average": 80.0, "median": 81.0, "stock_value": "22000"}, result
    call("/students", {"name": "Amina Yusuf", "score": 86})
    assert next(row for row in call("/students") if row["name"] == "Amina Yusuf")["score"] == 86
    call("/inventory", {"item_name": "Notebook", "quantity": 11, "price": "500"})
    assert call("/summary")["stock_value"] == "22500"
    call("/inventory", {"item_name": "Notebook", "quantity": 10, "price": "500"})
    try:
        call("/students", {"name": "Bad score", "score": 101})
    except HTTPError as error:
        assert error.code == 400
    else:
        raise AssertionError("A bad score was saved.")
    print("Both services work. CSV rows match. Reads, writes, and bad-data checks pass.")
