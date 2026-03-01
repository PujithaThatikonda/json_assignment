#Task-1 Build JSON Structure
import json
user_profile={"name":"Pujitha",
              "age":21,
              "email":"pujithathatikonda@gmail.com",
              "is_active":"Yes",
              "skills":['Python','SQL']}
data=json.dumps(user_profile,indent=4)
print(f"{data}\n")

#Task 2- Parse API Response
response='{"status": "success", "data": {"user_id": 101, "username": "alex99", "score": 87.5}}'
df=json.loads(response)
print(f"Username: {df["data"]["username"]}")
print(f"Score:{df["data"]["score"]}")
print(f"A message:User {df["data"]["username"]} scored {df["data"]["score"]} points\n")

#Task-3 Hande Nested JSON
nested_json={
    "name":"Priya",
    "address":{
        "city":"Bengaluru",
        "state":"Karnataka",
        "zip":"5060001"
    }
}
print(f"City:{nested_json["address"]["city"]}")
print(f"ZipCode:{nested_json["address"]["zip"]}")
nested_json["address"]["country"]="India"
print(f"Updated json:{json.dumps(nested_json,indent=3)}")

