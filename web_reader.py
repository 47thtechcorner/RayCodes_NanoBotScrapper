import sys
import requests
from bs4 import BeautifulSoup

def fetch_webpage(url):
    try:
        # Fetch the webpage with a standard browser header to avoid basic blocks
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=5)
        response.raise_for_status()
        
        # Parse the HTML and extract plain text
        soup = BeautifulSoup(response.text, 'html.parser')
        text = soup.get_text(separator=' ', strip=True)
        
        # Return the first 2000 characters for the local model to process
        return text[:2000] 
    except Exception as e:
        return f"Failed to read webpage. Error: {str(e)}"

if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(fetch_webpage(sys.argv[1]))
    else:
        print("Error: No URL provided.")