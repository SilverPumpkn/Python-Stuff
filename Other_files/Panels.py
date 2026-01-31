import requests
import os

# Directory to save images
save_directory = "downloaded_images"
if not os.path.exists(save_directory):
    os.makedirs(save_directory)

# Base URL for the API
api_url = "https://storage.googleapis.com/panels-api/data/20240806/content-1a"

def download_image(image_name):
    try:
        # Create the full URL for the image
        image_url = f"{api_url}{image_name}"
        
        # Send a request to the image URL
        response = requests.get(image_url)
        
        
        # Check if the request was successful (status code 200)
        if response.status_code == 200:
            # Create the full path to save the image
            file_path = os.path.join(save_directory, image_name)
            
            # Save the image
            with open(file_path, 'wb') as f:
                f.write(response.content)
            
            print(f"Image {image_name} downloaded successfully.")
        else:
            print(f"Failed to download {image_name}. Status code: {response.status_code}")
    except Exception as e:
        print(f"Error downloading {image_name}: {e}")

# Example list of image names
image_list = [
    "example_image_1.jpg",
    "example_image_2.jpg",
    "example_image_3.jpg"
]

# Download each image
for image_name in image_list:
    download_image(image_name)
