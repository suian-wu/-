'''

import json

json_str =
{"name": "敏熙", 
"language": 
        {"native":"English", 
        "other":"Chinese"
        }
        }

data = json.loads(json_str)
print(data["language"])
'''
import json

with open("test.json", "r", encoding="utf-8") as f:
    users = json.load(f)

for user in users:
    print(f"{user['name']} 的年龄是 {user['age']}")

print("HELLO")