import time
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

def fetch_page(url, retries=3, delay=2):
    """Fetches HTML/JSON with basic retry backoff logic for rate limits"""
    headers = {
        'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    req = Request(url, headers=headers)
    
    for attempt in range(retries):
        try:
            with urlopen(req, timeout=10) as response:
                if response.status == 200:
                    return response.read().decode('utf-8', errors='ignore')
        except HTTPError as e:
            if e.code == 429:
                wait = delay ** (attempt + 2)
                print(f"[!] Rate limited (429). Retrying in {wait}s...")
                time.sleep(wait)
            elif e.code in [500, 502, 503, 504]:
                wait = delay ** attempt
                print(f"[!] Server error ({e.code}). Retrying in {wait}s...")
                time.sleep(wait)
            else:
                print(f"[-] HTTP Error: {e.code}")
                raise e
        except (URLError, TimeoutError) as e:
            wait = delay ** attempt
            print(f"[!] Connection failed: {e}. Retrying in {wait}s...")
            time.sleep(wait)
            
    raise RuntimeError(f"Failed to fetch resource after {retries} attempts.")