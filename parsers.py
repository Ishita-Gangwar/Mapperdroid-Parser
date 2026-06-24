from html.parser import HTMLParser

class BoxParser(HTMLParser):
    """
    Custom state machine to parse specific HTML elements using a tag stack 
    to properly handle nested layouts.
    """
    def __init__(self, target_tag, attr_name, attr_val):
        super().__init__()
        self.target_tag = target_tag
        self.attr_name = attr_name
        self.attr_val = attr_val
        
        # Tracks nested structure state
        self.stack = []
        self.in_box = False
        
        self.results = []

    def handle_starttag(self, tag, attrs):
        attrs_dict = dict(attrs)
        self.stack.append((tag, attrs_dict))
        
        # Match target container footprint
        if tag == self.target_tag and attrs_dict.get(self.attr_name) == self.attr_val:
            self.in_box = True

    def handle_data(self, data):
        text = data.strip()
        if not text:
            return
            
        if self.in_box:
            self.results.append(text)

    def handle_endtag(self, tag):
        # Only step out if closing tag matches current stack context
        if tag == self.target_tag and self.in_box:
            if self.stack and self.stack[-1][0] == self.target_tag:
                self.in_box = False
                
        if self.stack:
            self.stack.pop()


def get_script_data(html, pattern):
    """Extracts raw string payload from script tags via boundary splits"""
    if pattern not in html:
        return None
    try:
        _, right = html.split(pattern, 1)
        payload, _ = right.split("</script>", 1)
        return payload.strip()
    except (ValueError, IndexError):
        return None