import requests
from bs4 import BeautifulSoup

def get_tweet_links(username):
    tweet_links = []
    url = f"https://twitter.com/{username}"
    response = requests.get(url)
    if response.status_code == 200:
        soup = BeautifulSoup(response.content, 'html.parser')
        tweets = soup.find_all('div', class_='tweet')
        for tweet in tweets:
            tweet_id = tweet['data-tweet-id']
            tweet_links.append(f"https://twitter.com/{username}/status/{tweet_id}")
    return tweet_links

# Example usage
username = "nmixxpics_"
links = get_tweet_links(username)
for link in links:
    print(link)
