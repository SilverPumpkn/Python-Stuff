import requests

endpoint = "https://automationintesting.online"
token = "lqW1wmWfHSjCEVFt"

def test_can_call_endpoint():
    response = requests.get(endpoint + "/room")
    assert response.status_code == 200
    
    pass
    data = response.json()
    print(data)
    assert "rooms"
    room = data['rooms'][0]
    # print(room)
    roomid = room['roomid']
    print("Roomid is: ", roomid)
    # return roomid

def test_can_post_endpoint():
    payload = {
	"username": "admin",
	"password": "password"
        }
    response = requests.post(endpoint + "/auth/login",  json=payload)
    assert response.status_code == 200
    pass
    # data = response.json()
    # print(data)

def test_can_book_rooms():
    response = requests.get(endpoint + "/room")
    # assert response.status_code == 200
    
    # pass
    data = response.json()
    # print(data)
    # assert "rooms"
    room = data['rooms'][0]
    # print(room)
    room_id = room['roomid']
    booking_payload = {
            "bookingdates": {
                "checkin": "2018-11-01",
                "checkout": "2018-11-01"
            },
            "depositpaid": True,
            "firstname": "Silver",
            "lastname": "Pumpkin",
            "roomid": room_id,
            "totalprice": 0
                    }
    headers = {'Authorization': 'Bearer ' + token}
    Booking_response = requests.post(endpoint + "/booking/",  json=booking_payload, headers=headers)
    # Booking_response_data = Booking_response.json()
    # print(Booking_response_data)

    try:
        Booking_response_data = Booking_response.json()
        print(Booking_response_data)
    except ValueError as e:
        print("Error:", e)
        print("Response Content:", Booking_response.content)

    assert Booking_response.status_code == 200, "Booking request failed with status code: " + str(Booking_response.status_code)



