import pyqrcode
import png
from pyqrcode import QRCode

s = "https://www.twitch.tv/syncopated15"

url = pyqrcode.create(s)

# Create and save the svg file naming "myqr.svg"
url.svg("myqr.svg", scale = 8)
  
# Create and save the png file naming "myqr.png"
url.png('myqr.png', scale = 6)

#generate a QR Code with imabe as background
qr = pyqrcode.create(s, error='L')
qr.png('myqr.png', scale = 6, background='imabe.png')