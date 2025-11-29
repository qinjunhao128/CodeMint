import random
import json
import string


# with open("code.json", "r") as f:
#     arr = json.load(f)
# arr = {"code": [], "used": {}}
arr = {"codes": []}
while len(arr["codes"]) < 200:
    code = ""
    # for i in range(10):
    #     flag = random.randint(0, 1)
    #     if flag:
    #         code = code + chr(random.randint(65, 90))
    #     else:
    #         code = code + chr(random.randint(97, 122))
    code = "".join(random.choices(string.ascii_letters + "1234567890", k=20))
    if code not in arr["codes"]:
        arr["codes"].append({"code": code, "used": "false"})


with open("code.json", "w") as f:
    json.dump(arr, f, indent=4)

print("complete successfully!")
