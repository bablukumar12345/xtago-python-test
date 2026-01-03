import re

def clean_product_name(name: str) -> str:
    name = name.lower()

    
    name = re.sub(r'pmp\s*£?\d+(\.\d+)?', '', name)
    name = re.sub(r'pm\s*£?\d+(\.\d+)?', '', name)
    name = re.sub(r'£\d+(\.\d+)?', '', name)

    
    for w in ['can', 'bottle', 'glass', 'pack']:
        name = re.sub(rf'\b{w}\b', '', name)

    
    name = re.sub(r'(\d+)\s*ml', r'\1ml', name)
    name = re.sub(r'\s+', ' ', name).strip()

    return name.title()
