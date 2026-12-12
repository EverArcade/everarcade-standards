import json
from pathlib import Path
from paid import paid
from sensor import check_sensor

if not __debug__:
    raise SystemExit("Run with Python assertions enabled")

inputs = json.loads(Path(__file__).with_name("fixture.json").read_text())
print(json.dumps({"sensor": check_sensor(inputs["temperature"]),
                  "paid_cases_passed": paid(inputs)}, sort_keys=True))
