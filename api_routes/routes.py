import requests

base_url = "https://api.thecatapi.com/v1"


def get_gatos():
    url = f"{base_url}/breeds"

    headers = {
        "x-api-key": "live_BtvSUfE9ldRPnZg7OxyafhJ1sMjHpoM7Atwmfos2E4Cek32DN3mMr6EYZzuO1kd9"
    }

    response = requests.get(url, headers=headers)
    return response.json()

def get_images():
    url = "https://api.thecatapi.com/v1/images/search"


    resposta = requests.get(url)
    return resposta.json()[0]