# Pixel Manipulation Image Encryptor

A simple Python-based image encryption tool that uses pixel manipulation to scramble and unscramble images. Built as part of the CodeCraft tasks.

## How It Works
This tool uses the *XOR bitwise operation* to manipulate the Red, Green, and Blue (RGB) values of each pixel in an image. 
Because the XOR operation is reversible, applying the same mathematical operation with the same encryption "key" to an already encrypted image will decrypt it back to its original state.

## Features
* Encrypts standard image files (JPG, PNG, etc.) by altering pixel values.
* Decrypts previously encrypted images using the exact same key.
* Simple, interactive Command Line Interface (CLI).

## Usage
1. Make sure you have Python and the Pillow library installed (pip install Pillow).
2. Run the script: python image_encryption.py
3. Follow the on-screen prompts to input your image path, output name, and a numeric encryption key (1-255).
4. *To decrypt*, run the tool again on the encrypted image using the exact same key.
