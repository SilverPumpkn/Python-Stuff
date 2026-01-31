import pyperclip
from pyautogui import hotkey, press
from zalgo_text import zalgo
from time import sleep

z = zalgo.zalgo()

while True:
    to_wrap = pyperclip.waitForNewPaste()
    pyperclip.copy(z.zalgofy(to_wrap.strip("\n").strip()))
    hotkey("ctrl", "v")
    sleep(.2)
    press("enter")
    print("Copied!")