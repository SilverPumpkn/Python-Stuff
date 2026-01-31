for track in tracks_list["items"]:
    if track.get("type") == "track":
        track_name = track.get("name")
                    # print(f"  Track Name: {track_name}")
        for track_name in tracks_list:
        print(f"  Track Name: {track_name}")



for track in tracks_list["items"]:  # Iterate over the list of track items
    if track.get("type") == "track":
        track_name = track.get("name")
        track_uri = track.get("uri")
        track_id = track_uri.split(":")[-1]  # Extract the ID from the URI
        track_id_dict[track_name] = track_id
        print(f"  Track Name: {track_name}")