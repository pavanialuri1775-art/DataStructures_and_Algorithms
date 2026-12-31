import requests
res=requests.get("https://pokeapi.co/api/v2/pokemon/pikachu")
print("Status Code:", res.status_code)
if res.status_code==200:
    data=res.json()
    print("Name:", data["name"])
else:
    print("Error:", res.status_code)
    
    
#error handling using try-except
try:
    res=requests.get("https://pokeapi.co/api/v2/pokemon/bulbasar")
    res.raise_for_status()
    data=res.json()
    print("Name:", data["name"])
except Exception as e:
    print("Error:", e)       
    
    
