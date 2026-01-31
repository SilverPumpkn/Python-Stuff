from dotenv import load_dotenv
import os
import base64
from requests import post, get
import json

load_dotenv()

client_id = os.getenv("CLIENT_ID")
client_secret = os.getenv("CLIENT_SECRET")

# print(client_id, client_secret)
track_id_dict = {}

def get_token():
    auth_string = client_id + ":" + client_secret
    auth_bytes = auth_string.encode("utf-8")
    auth_base64 = str(base64.b64encode(auth_bytes), "utf-8")

    # print(auth_base64)
    url = "https://accounts.spotify.com/api/token"
    headers = {
        "Authorization": "Basic " + auth_base64,
        "content-type": "application/x-www-form-urlencoded"
    }
    data = {"grant_type": "client_credentials"}
    result = post(url, headers=headers, data=data)
    json_result = json.loads(result.content)
    print(json_result)
    token = json_result["access_token"]
    return token

def get_auth_header(token):
    return{"Authorization": "Bearer " + token}

def get_artist_album_tracks(id, token):
    url = f"https://api.spotify.com/v1/albums/{id}"
    header = get_auth_header(token)
    result = get(url, headers=header)
    tracks = json.loads(result.content)
    result_json = json.dumps(tracks, ensure_ascii=False, indent=4)
    # formatted_json = json.dumps(result_json, ensure_ascii=False, indent=4)  # Format the JSON as a string
    # with open(output_file, 'w', encoding='utf-8') as file:
    #     file.write(result_json)  # Write the formatted JSON string to the file
    #     print(f"Formatted JSON data saved to {output_file}")
        # else:
        # print(f"Error: {response.status_code}")
    tracks_list = tracks.get("tracks", []) # putting it into a list
    # return(result_json)
    # print(result_json)
    # albums_list = extract_values(result_json, 'name')
    for track in tracks["tracks"]["items"]:
        if track.get("type") == "track":
            Track_name = track.get("name")
            track_uri = track.get("uri")
            track_id = track_uri.split(":")[-1]  # Extract the ID from the URI
            track_id_dict[Track_name] = track_id
            # Print the track name and ID dictionary
    for name, id in track_id_dict.items():
        print(f"{name}, : {id}")


            
    # print(track_id_dict)

token = get_token()
album_id = "7hzP5i7StxYG4StECA0rrJ"
output_file = "D:/Sai/Twice/twice_albums_tracks.json"
get_artist_album_tracks(album_id, token)
# extract_values(result_json, "name")
# print(token)
