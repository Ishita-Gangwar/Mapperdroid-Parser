import json

def save_json(data, filepath):
    """Dumps dictionary data to standard structured JSON file"""
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        print(f"[+] Output recorded to: {filepath}")
        return True
    except IOError as e:
        print(f"[-] File write error: {e}")
        return False