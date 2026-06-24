import json
from engine import fetch_page
from parsers import BoxParser
from storage import save_json

def pipeline_api_html(api_url, filename):
    print(f"\n[*] Processing API stream -> {api_url}")
    try:
        # Get dynamic JSON packet
        raw_res = fetch_page(api_url)
        data = json.loads(raw_res)
        
        # Handle fallback for content blocks
        html = data.get("content", "")
        if not html and "mcontent" in data:
            html = data["mcontent"].get("content", "")
            
        if not html:
            print("[-] Error: 'content' key missing from JSON payload structure.")
            return

        # Parse data panels using our custom state engine
        parser = BoxParser(target_tag="div", attr_name="class", attr_val="panel-heading")
        parser.feed(html)
        
        # Package and dump
        output = {
            "source": api_url,
            "title": data.get("title", "Untitled Page"),
            "data": parser.results
        }
        save_json(output, filename)
        
    except Exception as e:
        print(f"[-] Pipeline execution failure: {e}")

if __name__ == "__main__":
    # Target Angular API stream discovered via DevTools Network panel
    target_api = "https://iitjammu.ac.in/api/pagebyslug_lang/calendar-schedule-time-table&EN"
    
    pipeline_api_html(target_api, "iit_jammu_data.json")