import time
import requests
import random
import logging
from concurrent.futures import ThreadPoolExecutor, as_completed

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
    handlers=[
    logging.FileHandler("sbs_api_monitor.log"),
    logging.StreamHandler()
    ]
)

def current_milli_time():
    return int(round(time.time() * 1000))


def get_headers():

    """
    method containing user agents that hit api method can use while hitting the API
    """

    return {
    "User-Agent": random.choice([
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 13_4) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.4 Safari/605.1.15",
    "Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.6099.144 Mobile Safari/537.36"
    ]),
    "Accept": "/",
    "Referer": "https://programs.sbs.co.kr/enter/gayo",
    "Accept-Language": "en-US,en;q=0.9"
    }


def hit_api(name, url, attempt):

    """
    Method for hitting the api
    """

    headers = get_headers()
    try:
        logging.info("INFO: [%s] Hitting %s", attempt, name)
        r = requests.get(url, headers=headers, timeout=8)
        logging.info("INFO: ")
        logging.info("[%s] %s - Status: %s", attempt, name, r.status_code)

        if r.status_code != 200:
            logging.warning("%s: Non-200 response, cooling off...", name)
            time.sleep(60)
        else:
            logging.info(": Get request success")

    except Exception as e:
        logging.warning("[%s] Request failed for %s: %s", attempt, name, e)
        time.sleep(5)

def main():

    """main method"""
    counter = 0
    max_workers = 10000 # You can adjust thread count

    while True:
        token = str(current_milli_time())
        apis = {
            "BV": f"https://api.board.sbs.co.kr/bbs/V1.0/basic/board/comment/lists/show?callback=commentListCallback_inkigayo_pt01&offset=0&limit=10&action_type=callback&board_code=inkigayo_pt01&board_no=464071&_t={token}&jwt-token=&_={token}"
        }
    
        with ThreadPoolExecutor(max_workers=max_workers) as executor: 
            futures = [executor.submit(hit_api, name, url, counter + i + 1) for i, (name, url) in enumerate(apis.items())] 
        
        for _ in as_completed(futures): 
            pass

            counter += len(apis) 
            logging.info(" INFO: Request count: %s", counter)
            time.sleep(7) # Delay between each full round

            if counter % 200 == 0: 
                logging.info("Pausing 25s to avoid rate-limiting...") 
                time.sleep(25)

if __name__ == "__main__":
    main()