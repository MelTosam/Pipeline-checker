# with open("workflow_role.yml", encoding="utf-8") as f:
#     for line in f.readlines():
#         if "aws-access-key-id" in line.lower():
#             print("STORED KEYS found")
#         if "role-to-assume" in line.lower():
#             print("TEMPORARY ROLE found")

# with open("tests/test_role.yml", encoding="utf-8") as f:
#     found_keys = False
#     found_role = False
#     for line in f.readlines():
#         if "aws-access-key-id" in line.lower():
#             found_keys = True
#         if "role-to-assume" in line.lower():
#             found_role = True   


      
from pathlib import Path
shelf = Path(input("which folder do you want to scan? "))
for item in shelf.glob("*.yml"):
    print(item)
    with open(item, encoding="utf-8") as f:
        found_keys = False
        found_role = False

        for line in f.readlines():
            if "aws-access-key-id" in line.lower():
                found_keys = True
            if "role-to-assume" in line.lower():
                found_role = True  

        if found_keys and not found_role:
            print("stored keys found")
        if found_role and not found_keys:
            print("role to assume found")    
        if found_keys and found_role:
            print("both found, check by hand")
        if not found_keys and not found_role:
            print("no AWS login found")
