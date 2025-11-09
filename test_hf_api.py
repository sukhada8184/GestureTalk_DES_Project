import requests
import json

def test_hf_api():
    # Use the API key from your secrets.toml
    API_KEY = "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"
    
    # Test endpoint and headers
    url = "https://api-inference.huggingface.co/models/google/flan-t5-base"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    # Simple test payload
    payload = {
        "inputs": "Convert these letters to a sentence: H E L L O",
        "parameters": {
            "max_length": 50,
            "temperature": 0.7
        }
    }
    
    print("Testing Hugging Face API connection...")
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=10)
        print(f"\nStatus Code: {response.status_code}")
        
        if response.status_code == 200:
            print("\nSuccess! API is working.")
            print("\nResponse:")
            print(json.dumps(response.json(), indent=2))
        elif response.status_code == 401:
            print("\nError: Invalid API key or insufficient permissions")
        elif response.status_code == 503:
            print("\nModel is loading. This is normal for the first request.")
            print("Response:", response.json())
        else:
            print(f"\nUnexpected status code: {response.status_code}")
            print("Response:", response.text)
            
    except requests.exceptions.RequestException as e:
        print(f"\nConnection Error: {str(e)}")

if __name__ == "__main__":
    test_hf_api()