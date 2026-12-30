import re
r = re.compile(r"\s*[\(\[]\s*(?:HD|4K)\s*[\)\]]")
print(r.pattern)
