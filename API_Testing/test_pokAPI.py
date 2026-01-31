import requests
# import uuid
Endpoint = " https://pokeapi.co/api/v2"

berry = "cheri"
berries_id = "1"
Pokemon_name = input("enter pokemon name: ")
def test_can_get_berries():
    response = requests.get(Endpoint + "/berry/"+ berry)
    get_berries_response = response.json()
    assert response.status_code == 200
    # print(get_berries_response)
    assert get_berries_response['item']['name'] == "cheri-berry"


def test_can_get_berries_id():
    response = requests.get(Endpoint + "/berry/" + berries_id)
    get_berry_id_response = response.json()
    assert response.status_code == 200
    assert get_berry_id_response['id'] == 1
    # print(get_berry_id_response)
    

def test_can_get_pokemon_details():
    response = requests.get(Endpoint + "/pokemon/" + Pokemon_name)
    get_Pokemon_response = response.json()
    assert response.status_code == 200
    assert get_Pokemon_response['forms'][0]['name'] == Pokemon_name