from PIL import Image
import os

def encrypt_decrypt_image(input_path, output_path, key):
    try:
        # Open the image
        img = Image.open(input_path)
        pixels = img.load()
        
        width, height = img.size
        
        # Loop through every single pixel in the image
        for x in range(width):
            for y in range(height):
                r, g, b = pixels[x, y]
                
                # Apply XOR operation to each color channel using the key
                # This manipulates the pixel values to scramble the image
                encrypted_r = r ^ key
                encrypted_g = g ^ key
                encrypted_b = b ^ key
                
                # Update the pixel with the new manipulated values
                pixels[x, y] = (encrypted_r, encrypted_g, encrypted_b)
                
        # Save the modified image
        img.save(output_path)
        print(f"\n[+] Success! Image saved to {output_path}")
        
    except Exception as e:
        print(f"\n[-] Error processing image: {e}")

def main():
    print("--- Basic Image Encryptor / Decryptor ---")
    print("Note: Since this uses XOR, running an encrypted image through this tool with the same key will decrypt it.")
    
    input_path = input("\nEnter the path to the image file (e.g., photo.jpg): ")
    
    if not os.path.exists(input_path):
        print("[-] Error: File does not exist.")
        return

    output_path = input("Enter the output file name (e.g., encrypted_photo.png): ")
    
    try:
        key = int(input("Enter an encryption key (an integer between 1 and 255): "))
        if not (1 <= key <= 255):
            print("[-] Key must be between 1 and 255.")
            return
    except ValueError:
        print("[-] Invalid key. Please enter a number.")
        return

    encrypt_decrypt_image(input_path, output_path, key)

if __name__ == "__main__":
    main()