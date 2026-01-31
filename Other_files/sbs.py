import time
import requests

current_milli_time = int(round(time.time() * 1000))
token = str(current_milli_time)

api = f"https://api.board.sbs.co.kr/bbs/V2.0/basic/board/detail/26868?callback=boardViewCallback_inkigayo_pt03&action_type=callback&board_code=inkigayo_pt03&jwt-token=&_={token}"

counter = 0
while True:
    r = requests.get(api)
    print('Status code:', r.status_code)
    counter += 1
    print('Number:', counter)
    if counter == 200:
        print('Pausing for 25 secs')
        time.sleep(25)
        counter = 0
    if r.status_code != 200:
        print('Rate limited')
        time.sleep(100)
        counter = 0
    else:
        continue