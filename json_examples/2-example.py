import json

f=open('json-data.json','r')
data=json.load(f)
print(data)
print(type(data))
f.close