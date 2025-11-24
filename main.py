import qrcode

url = input("Provide a URL: ").strip()
file = "qrcode.png"

qr = qrcode.QRCode()
qr.add_data(url)

img = qr.make_image()
img.save(file)

print("qr code made")

#very simple, but very cool