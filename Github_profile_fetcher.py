import requests

def get_profile(username):
    url = f"https://api.github.com/users/{username}"
    try:
        r = requests.get(url,timeout=5)
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}" )
        return
    if r.status_code ==404:
        print("User not found.")
    elif r.status_code in (400,429):
        print("Bad request or rate limit exceeded.")
    elif r.status_code ==200:
        d = r.json()
        print("Name:"  ,d["name"])
        print("Public Repos:", d["public_repos"])
        print("Followers:", d["followers"])
    else:
        print("An unexpected error occurred. Status code:", r.status_code)

get_profile(input("Enter GitHub username: "))    
