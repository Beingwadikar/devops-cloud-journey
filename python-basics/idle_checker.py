servers = [
    {"name": "web-1", "cpu": 62},
    {"name": "test-1", "cpu": 2},
    {"name": "db-1", "cpu": 45},
    {"name": "demo-1", "cpu": 1}
]

print(servers)


for s in servers:
    print(s["name"])

for s in servers:
    if s["cpu"] < 5:
        print("Idle:", s["name"])

count = 0

for s in servers:
    if s["cpu"] < 5:
        count = count + 1

print("Total idle servers:", count)

print("Possible saving: Rs 2100")