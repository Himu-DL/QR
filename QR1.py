import qrcode
from PIL import Image

qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4
)

qr.add_data("https://www.instagram.com/1itz_himanshu/")
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white").convert('RGB')

# open logo
logo = Image.open("insta.jpg")

# resize logo
logo = logo.resize((80, 80))

# center position
pos = (
    img.size[0] // 2 - logo.size[0] // 2,
    img.size[1] // 2 - logo.size[1] // 2
)

# paste with transparency support
img.paste(logo, pos, mask=logo if logo.mode == 'RGBA' else None)

img.save("insta_logo_qr.png")
img.show()