import pyqrcode

text = "welcome to LBRCE"
qr = pyqrcode.create(text)
qr.svg("LBRCE.svg", scale=8)  # scale=20 is big; 8 is usually enough
print("QR code generated and saved as LBRCE.svg")
