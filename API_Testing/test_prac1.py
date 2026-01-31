import requests
# import uuid
Endpoint = "https://automationexercise.com/api"


def test_can_call_endpoint():
    response = requests.get(Endpoint + "/productsList")
    assert response.status_code == 200
    pass

    # data = response.json()
    # print(data)

def test_can_post_endpoint():
    response = requests.post(Endpoint + "/productsList")
    assert response.status_code == 200
    assert response.json()['responseCode'] == 405
    pass

    # data = response.json()
    # print(data)

def test_can_get_allbrands():
    response = requests.get(Endpoint + "/brandsList")
    assert response.status_code == 200
    assert response.json()['responseCode'] == 200
    pass

    # data = response.json()
    # print(data)

def test_can_post_allbrands():
    response = requests.post(Endpoint + "/brandsList")
    assert response.status_code == 200
    assert response.json()['responseCode'] == 405
    pass

def test_can_search_product():
    response = requests.post(Endpoint + "/searchProduct")
    assert response.status_code == 200
    assert response.json()['responseCode'] == 400
    pass

    data = response.json()
    print(data)

