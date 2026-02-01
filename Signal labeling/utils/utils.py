import re

def clean_column_name(name: str) -> str:
    return re.sub(r"\s+", "_", name.strip().lower())

def is_number(x):
    try:
        float(x)
        return True
    except:
        return False
