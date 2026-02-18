import qrcode as qr
link=input("")
img=qr.make(link)
img.save("hii.png")