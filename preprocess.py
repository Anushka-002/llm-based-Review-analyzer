import re

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^\w\s.]', '', text)  #sentence splitting
    
    return text.strip()