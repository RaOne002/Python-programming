### Basic Qr code :- 
# import qrcode as qr
# img = qr.make("https://www.youtube.com//")
# img.save("youtube_qr.png")


### Advance qr code :-
import qrcode
from PIL import Image

qr = qrcode.QRCode(version=1,
                    error_correction=qrcode.constants.ERROR_CORRECT_H,
                    box_size=10, border=4)
qr.add_data("https://www.youtube.com//")
qr.make(fit=True)
img = qr.make_image(fill_color="red", back_color="yellow")
img.save("youtube_qr2.png")