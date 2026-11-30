import re

def to_iso_date(text):
    m = re.fullmatch(r"(\d{2})/(\d{2})/(\d{4})", text)
    if m is None:
        return None
    day, month, year = m.groups()
    return f"{year}-{month}-{day}"

print(to_iso_date("03/11/2026"))
print(to_iso_date("2026-11-02"))
print(to_iso_date("3/11/2026"))

"""
2026-11-03
None
None
"""
