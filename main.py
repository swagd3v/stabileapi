import os
from pathlib import Path
import shutil
import requests
import json



os.makedirs("images6969", exist_ok=True)

# Hugging Face Image Generation
def generate_image_from_huggingface(prompt, filename="generated_image.png"):
    try:
        # Get API token - try environment variable first, then ask user
        API_TOKEN = os.getenv("HUGGINGFACE_API_TOKEN")
        
        if not API_TOKEN:
            API_TOKEN = input("Enter your Hugging Face API token: ").strip()
            if not API_TOKEN:
                print("No token provided. Exiting.")
                return None
        
        # Popular image generation models you can use:
        # "runwayml/stable-diffusion-v1-5"
        # "stabilityai/stable-diffusion-2-1"
        # "CompVis/stable-diffusion-v1-4"
        # Try multiple models until one works
        models_to_try = [
            "black-forest-labs/FLUX.1-schnell",
            "stabilityai/stable-diffusion-2-1",
            "CompVis/stable-diffusion-v1-4",
            "runwayml/stable-diffusion-v1-5",
            "Lykon/DreamShaper"
        ]
        
        headers = {"Authorization": f"Bearer {API_TOKEN}"}
        
        for model_id in models_to_try:
            print(f"Trying model: {model_id}")
            API_URL = f"https://api-inference.huggingface.co/models/{model_id}"
            print(f"API URL: {API_URL}")
            
            response = requests.post(
                API_URL,
                headers=headers,
                json={"inputs": prompt}
            )
            
            print(f"Response status: {response.status_code}")
            
            if response.status_code == 200:
                # Save the image to the images folder
                image_path = f"images6969/{filename}"
                with open(image_path, "wb") as f:
                    f.write(response.content)
                print(f"Image saved to: {image_path}")
                return image_path
            else:
                print(f"Error: {response.status_code}")
                print(response.text)
                print("Trying next model...\n")
        
        # If we get here, none of the models worked
        print("All models failed. The Inference API might be having issues today.")
        return None
    
    except KeyboardInterrupt:
        print("\nOperation cancelled by user")
        return None
    except Exception as e:
        print(f"Unexpected error: {e}")
        return None

# Example usage with unique filenames and more varied prompts:
import datetime
import random

timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")

# Add random elements to make each image more unique
styles = ["realistic", "cartoon", "watercolor", "digital art", "photographic"]
colors = ["orange", "black", "white", "gray", "tabby"]
accessories = ["sunglasses", "a hat", "a bow tie", "a scarf", "glasses"]

style = random.choice(styles)
color = random.choice(colors)
accessory = random.choice(accessories)

prompt = f"a cute {color} cat wearing {accessory}, {style} style"
filename = f"cat_{timestamp}.png"

print(f"Generating: {prompt}")
generate_image_from_huggingface(prompt, filename)
