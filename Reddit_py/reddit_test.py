from dotenv import load_dotenv
import os
import base64
import requests
import requests.auth
from requests import post, get
import json
import praw
import re

load_dotenv()

client_id = os.getenv("app_name")
client_secret = os.getenv("app_secret")
# client_username = os.getenv("CLIENT_USER")
client_password = os.getenv("app_pswrd")

# client_auth = requests.auth.HTTPBasicAuth(client_id, client_secret)
# post_data = {"grant_type": "password", "username": 'nailedCoffin', "password": client_password}
# headers = {"User-Agent": "ChangeMeClient/0.1 by nailedCoffin"}
# response = requests.post("https://www.reddit.com/api/v1/access_token", auth=client_auth, data=post_data, headers=headers)
# response.json()
# print(response.json())

# Initialize the Reddit API client with your credentials
reddit = praw.Reddit(
    client_id=client_id,
    client_secret=client_secret,
    user_agent='ChangeMeClient/0.1 by nailedCoffin',
    username='nailedCoffin',
    password=client_password
)
# Replace 'your_client_id', 'your_client_secret', 'your_user_agent', 'your_reddit_username', and 'your_reddit_password'
# with your Reddit API credentials.
# Set the subreddit you want to search in
subreddit_name = 'r/nmixx'  # Replace with the subreddit name you want to search in

# Define the title format you're looking for
title_format = r'\d{6}'  # This regular expression matches a 6-digit pattern (yyddmm)

# Get the latest posts from the subreddit
subreddit = reddit.subreddit(subreddit_name)
posts = subreddit.hot(limit=1)  # You can adjust the 'limit' based on your needs

for submission in reddit.subreddit('nmixx').hot(limit=2):
    
    # if re.match(title_format, post.title):
        # print(f"Title: {post.title}")
        # print(f"URL: {post.url}")
        # print("-----------------------")

# # Iterate through the posts and filter based on the title format
# for post in posts:
#     if re.match(title_format, post.title):
#         print(f"Title: {post.title}")
#         print(f"URL: {post.url}")
#         print("-----------------------")