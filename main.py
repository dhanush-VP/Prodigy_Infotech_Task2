from PIL import Image
import numpy as np


def encrypt_image(image_path, key):
    img = Image.open(image_path)
    arr = np.array(img)

    encrypted_arr = arr ^ key

    encrypted_img = Image.fromarray(encrypted_arr.astype('uint8'))
    encrypted_img.save("encrypted.png")
    print("Image encrypted and saved as encrypted.png")

    return encrypted_img


def decrypt_image(image_path, key):
    img = Image.open(image_path)
    arr = np.array(img)

    decrypted_arr = arr ^ key

    decrypted_img = Image.fromarray(decrypted_arr.astype('uint8'))
    decrypted_img.save("decrypted.png")
    print("Image decrypted and saved as decrypted.png")

    return decrypted_img


if __name__ == "__main__":
    image_path = "Orginal_Img.jpg"

    key = 180

    encrypt_image(image_path, key)

    DK = input("Do You Want Decrypt Img (Yes/No) : ").lower()
    if DK == "yes":
        decrypt_image("encrypted.png", key)
    else:
        print("Thank You")
