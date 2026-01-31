from dotenv import load_dotenv
import os
import base64
from requests import post, get
import json

load_dotenv()

client_id = os.getenv("CLIENT_ID")
client_secret = os.getenv("CLIENT_SECRET")

album_id_dict = {}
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

def get_artist_albums(id, token):
    url = f"https://api.spotify.com/v1/artists/{id}/albums"
    header = get_auth_header(token)
    result = get(url, headers=header)
    albums = json.loads(result.content)
    result_json = json.dumps(albums, ensure_ascii=False, indent=4)
    items = albums.get("items", [])
    # return(result_json)
    # print(result_json)
    # albums_list = extract_values(result_json, 'name')
    # with open(output_file, 'w', encoding='utf-8') as file:
    #     file.write(result_json)  # Write the formatted JSON string to the file
    #     print(f"Formatted JSON data saved to {output_file}")
    for item in items:
        if item.get("type") == "album":
            album_name = item.get("name")
            album_uri = item.get("uri")
            album_id = album_uri.split(":")[-1]  # Extract the ID from the URI
            album_id_dict[album_name] = album_id
            print(f"Album: {album_name}")
            # for albums, ids in album_id_dict.items():
            url = f"https://api.spotify.com/v1/albums/{album_id}"
            result = get(url, headers=header)
            tracks = json.loads(result.content)
            result_json = json.dumps(tracks, ensure_ascii=False, indent=4)
            tracks_list = tracks.get("tracks", []) # putting it into a list
            for track in tracks_list:
                if track.get("type") == "track":
                    track_name = track.get("name")
                    # print(f"  Track Name: {track_name}")
                    for track_name in tracks_list:
                        print(f"  Track Name: {track_name}")
                    track_uri = track.get("uri")
                    track_id = track_uri.split(":")[-1]  # Extract the ID from the URI
                    track_id_dict[track_name] = track_id
                # print("\d",Track_name)
                        # Print the track name and ID dictionary
                # for name, id in track_id_dict.items():
                #     print(f"{name}, : {id}")
    # print("Album: ",album_id_dict)

token = get_token()
artist_id = "7n2Ycct7Beij7Dj7meI4X0"
output_file = "D:/Sai/Twice/twice_albums.json"
get_artist_albums(artist_id, token)
# extract_values(result_json, "name")
# print(token)