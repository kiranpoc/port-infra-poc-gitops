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

if __name__ == "__main__":
    token = get_access_token(CLIENT_ID, CLIENT_SECRET)
    print(token)
    #export_blueprints(token)
    #export_scorecards(token)