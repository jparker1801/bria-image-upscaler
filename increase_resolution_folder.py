import base64
import os
import requests
from dotenv import load_dotenv

load_dotenv()
bria_api_key = os.getenv("BRIA_API_KEY")

def increase_resolution_function(base64_string, output_filename): 
    url = "https://engine.prod.bria-api.com/v2/image/edit/increase_resolution"
    headers = {"Content-Type": "application/json", "api_token": bria_api_key}
    payload = {"image": base64_string, "sync": True}

    if base64_string:
        print("Base64 String made it to increase_resolution function")

    try:
        response = requests.post(url, json=payload, headers=headers)

        try: 
            result = response.json()
        except Exception:
            print("Error: Failed to Parse JSON Response:", response.text)
            return None

        image_url = result["result"]["image_url"]
        
        project_dir = os.path.dirname(os.path.abspath(__file__))
        output_dir = os.path.join(project_dir, "image_resolution_increased")
        os.makedirs(output_dir, exist_ok=True)

        save_path_resolution = os.path.join(output_dir, output_filename)

        image_response = requests.get(image_url)
        if image_response.status_code == 200:
            with open(save_path_resolution, "wb") as f:
                f.write(image_response.content)
            print(f"Image saved to {save_path_resolution}")
        else:
            print(f"Failed to save image. Status code: {image_response.status_code}")

        print("Save Path:", save_path_resolution)
        return {
            "save_path_resolution": save_path_resolution,
        }
    
    except Exception as e:
        print("Error processing API response:", str(e))
        return None
