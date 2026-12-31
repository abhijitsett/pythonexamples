import json

user_data = {
    "id": 101,
    "username": "alex_dev",
    "is_active": True,
    "balance": None,
    "skills": ["Python", "AWS", "Terraform"],
    "address": {
        "city": "Hyderabad",
        "country": "India"
    }
}

print(json.dumps(user_data,indent=4,sort_keys=True))

f=open('json-data.json','w')
json.dump(user_data,f,indent=4,sort_keys=True)
f.close
