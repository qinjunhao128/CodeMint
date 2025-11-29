import random
import json
import string


arr = {"codes": []}
while len(arr["codes"]) < 200:
    code = ""
    code = "".join(random.choices(string.ascii_letters + "1234567890", k=20))
    code = "-".join([code[i : i + 5] for i in range(0, len(code), 5)])
    if code not in arr["codes"]:
        arr["codes"].append({"code": code, "used": "false"})


with open("code.json", "w") as f:
    json.dump(arr, f, indent=4)

print("complete successfully!")
