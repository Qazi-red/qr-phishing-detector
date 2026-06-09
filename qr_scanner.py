from pyzbar.pyzbar import decode
from PIL import Image

def scan_qr(image_path):

    try:
        image = Image.open(image_path)

        decoded_objects = decode(image)

        if decoded_objects:
            return decoded_objects[0].data.decode("utf-8")

        return None

    except Exception as e:
        print("QR Scan Error:", e)
        return None