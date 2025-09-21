import qrcode
from PIL import Image

# SIMPLE QRCode:
qrimage = qrcode.make("https://isbah-ali.github.io/Portfolio/")
qrimage.save("Portfolio.png")

# CUSTOM QRCode with custom colors, borders and size

# Changes made in this variable qr, nlw thois variable can be used everywhere
qr = qrcode.QRCode(version=1, 
                   error_correction=qrcode.constants.ERROR_CORRECT_H,
                   box_size=10, border=4)

qr.add_data("https://isbah-ali.github.io/Portfolio/")
qr.make(fit=True)  # When data is given above fit is true and qrcode generates
img = qr.make_image(fill_color = "purple", back_color = "white")
img.save("Isbah_Portfolio.png")
