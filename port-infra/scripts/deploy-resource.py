from pathlib import Path

import requests
import os
import json

BASE_URL = "https://api.port.io/v1"
CLIENT_ID = os.environ["PORT_CLIENT_ID"]
CLIENT_SECRET = os.environ["PORT_CLIENT_SECRET"]

def get_access_token(client_id: str, client_secret: str) -> str:
    response = requests.post(
        f"{BASE_URL}/auth/access_token",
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
        f"{BASE_URL}/blueprints/{identifier}",
        headers=headers
    )

    if response.status_code == 404:
        response = requests.post(
            f"{BASE_URL}/blueprints",
            headers=headers,
            json=blueprint
        )
    else:
        response = requests.put(
            f"{BASE_URL}/blueprints/{identifier}",
            headers=headers,
            json=blueprint
        )

    response.raise_for_status()
    return response.json()

if __name__ == "__main__":
    access_token = get_access_token(CLIENT_ID, CLIENT_SECRET)

    blueprints_dir = Path("port-infra/resources/blueprints")

    for json_file in blueprints_dir.glob("*.json"):
        
        with open(json_file, "r") as f:
            blueprint = json.load(f)

        print(f"Upserting blueprint: {blueprint['identifier']}")    
        
        upsert_blueprint(access_token, blueprint)