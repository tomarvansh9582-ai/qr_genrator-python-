import qrcode as qr
from PIL import Image
r=qr.QRCode(version=1,
    box_size=10,
    border=5)
r.add_data("hii")
r.make(fit=True)
img=r.make_image(fill_colour="red",back_color="yellow")
img.save("hii2.png")
