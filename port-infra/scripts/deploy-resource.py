import requests
import os
import json

BASE_URL = "https://api.port.io/v1"
CLIENT_ID = os.environ["PORT_CLIENT_ID"]
CLIENT_SECRET = os.environ["PORT_CLIENT_SECRET"]

def get_access_token(client_id: str, client_secret: str) -> str:
    response = requests.post(
        "https://api.port.io/v1/auth/access_token",
        json={
            "clientId": client_id,
            "clientSecret": client_secret
        },
        verify=False
    )

    response.raise_for_status()
    return response.json()["accessToken"]

def upsert_blueprint(access_token, blueprint):
    identifier = blueprint["identifier"]

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json"
    }

    response = requests.get(
        f"https://api.getport.io/v1/blueprints/{identifier}",
        headers=headers
    )

    if response.status_code == 404:
        response = requests.post(
            "https://api.getport.io/v1/blueprints",
            headers=headers,
            json=blueprint
        )
    else:
        response = requests.put(
            f"https://api.getport.io/v1/blueprints/{identifier}",
            headers=headers,
            json=blueprint
        )

    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    access_token = get_access_token(CLIENT_ID, CLIENT_SECRET)

    with open("port-infra/resources/blueprints/service_request.json", "r") as f:
        blueprint = json.load(f)

    print(f"Upserting blueprint: {blueprint['identifier']}")    
    
    upsert_blueprint(access_token, blueprint)