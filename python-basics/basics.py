name = "Cloud Engineer"

print("Hello", name)

for i in range(1, 4):
    print("Project", i)

age = 10

if age >= 18:
    print("Adult")
else:
    print("Minor")

def add(a, b):
    return a + b

print(add(2, 3))

projects = ["Notes API", "Terraform", "Cloud Waste Guard"]

print(projects)

project_info = {
    "name": "Cloud Waste Guard",
    "type": "DevOps",
    "status": "Learning"
}

print(project_info)

print(project_info["name"])

try:
    print(10 / 2)
except:
    print("Error aaya")
