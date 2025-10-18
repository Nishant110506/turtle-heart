import qrcode

# --- Your turtle heart code ---
heart_code = """import math
from turtle import *

# --- Heart shape functions ---
def hearta(k):
    return 15 * math.sin(k) ** 3

def heartb(k):
    return 12 * math.cos(k) - 5 * math.cos(2*k) - 2 * math.cos(3*k) - math.cos(4*k)

# --- Turtle setup ---
speed(0)
bgcolor("black")
pensize(1)
hideturtle()

# --- Draw glowing heart effect ---
for i in range(10000):
    goto(hearta(i) * 20, heartb(i) * 20)
    for j in range(1):
        color("#022BB1")  # pinkish glow color "#f73487"
        goto(0, 0)

done()
"""

# --- Generate QR code ---
qr = qrcode.QRCode(
    version=None,       # automatic size
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)
qr.add_data(heart_code)
qr.make(fit=True)

# --- Save as image ---
img = qr.make_image(fill_color="black", back_color="white")
img.save("heart_code_qr.png")

print("✅ QR code saved as 'heart_code_qr.png'. Scan it to get the code!")
