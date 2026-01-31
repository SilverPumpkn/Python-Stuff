import time
import requests
import random
import logging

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

# Load proxies from file (one per line)
# with open("proxies_list2.txt") as f:
#     proxies_list = [line.strip() for line in f if line.strip()]

# def get_random_proxy():
#     proxy = random.choice(proxies_list)
#     return {
#         "http": proxy,
#         "https": proxy
#     }

# Browser-like headers
def get_headers():
    return {
        "User-Agent": random.choice([
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 13_4) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.4 Safari/605.1.15",
            "Mozilla/5.0 (Linux; Android 13; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.6099.144 Mobile Safari/537.36"
        ]),
        "Accept": "*/*",
        "Referer": "https://programs.sbs.co.kr/enter/gayo",
        "Accept-Language": "en-US,en;q=0.9"
    }

counter = 0

while True:
    token = str(current_milli_time())

    # TalkThatTalk = f"https://api.board.sbs.co.kr/bbs/V2.0/basic/board/detail/457655?callback=boardViewCallback_inkigayo_pt01&action_type=callback&board_code=inkigayo_pt01&jwt-token=&_={token}"

    # JihyoZone = f"https://api.board.sbs.co.kr/bbs/V2.0/basic/board/detail/461116?callback=boardViewCallback_inkigayo_pt01&action_type=callback&board_code=inkigayo_pt01&jwt-token=&_={token}"

    # NayeonPop = f"https://api.board.sbs.co.kr/bbs/V2.0/basic/board/detail/439591?callback=boardViewCallback_inkigayo_pt01&action_type=callback&board_code=inkigayo_pt01&jwt-token=&_={token}"

    # NayeonABCD = f"https://api.board.sbs.co.kr/bbs/V2.0/basic/board/detail/462375?callback=boardViewCallback_inkigayo_pt01&action_type=callback&board_code=inkigayo_pt01&jwt-token=&_={token}"

    # apis = [TalkThatTalk , JihyoZone, NayeonPop, NayeonABCD]

    apis = {
    # "NMIXX - KNOW ABOUT ME": f"https://api.board.sbs.co.kr/bbs/V2.0/basic/board/detail/463343?callback=boardViewCallback_inkigayo_pt01&action_type=callback&board_code=inkigayo_pt01&jwt-token=&_={token}",
    # "NMIXX - Love Me Like This":    f"https://api.board.sbs.co.kr/bbs/V2.0/basic/board/detail/459961?callback=boardViewCallback_inkigayo_pt01&action_type=callback&board_code=inkigayo_pt01&jwt-token=&_={token}",
    "BV": "https://api.board.sbs.co.kr/bbs/V1.0/basic/board/comment/lists/show?callback=commentListCallback_inkigayo_pt01&offset=0&limit=10&action_type=callback&board_code=inkigayo_pt01&board_no=464071&_t=1760963247866&jwt-token=&_={token}"
    }

    for name, api in apis.items():
        # logging.info([api])
        try:
            # proxy = get_random_proxy()
            headers = get_headers()
            logging.info(f"hitting {name}")
            # r = requests.get(api, headers=headers, proxies=proxy, timeout=8)
            r = requests.get(api, headers=headers, timeout=8)
            # logging.info(f"[{counter+1}] Proxy: {proxy['http']} Status: {r.status_code}")
            logging.info(f"[{counter+1}] ,Status: {r.status_code}")
            counter += 1
            time.sleep(7)
            
            # sleep_duration = random.randint(10, 99)
            # logging.info(f"Api hit is {name}, Sleeping for {sleep_duration} seconds...")
            # time.sleep(sleep_duration)

            if counter % 200 == 0:
                logging.info("Pausing for 25 seconds to avoid rate-limiting...")
                time.sleep(25)

            if r.status_code != 200:
                logging.info("Rate-limited or error. Cooling off for 100 seconds...")
                time.sleep(100)
                counter = 0

        except Exception as e:
            # logging.info(f"\nRequest failed: {e} for api {api}")
            logging.info(f"Request failed:for api {name}")
            logging.info(f"{e}\n")
            # time.sleep(5)
