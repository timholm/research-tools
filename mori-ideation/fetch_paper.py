import urllib.request
import re
import html

url = "https://arxiv.org/html/2603.19044v1"
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
resp = urllib.request.urlopen(req, timeout=30)
raw = resp.read().decode("utf-8")

# Strip HTML tags for readability
text = re.sub(r"<script[^>]*>.*?</script>", "", raw, flags=re.DOTALL)
text = re.sub(r"<style[^>]*>.*?</style>", "", text, flags=re.DOTALL)
text = re.sub(r"<[^>]+>", " ", text)
text = html.unescape(text)
text = re.sub(r"[ \t]+", " ", text)
text = re.sub(r"\n{3,}", "\n\n", text)
print(text[:80000])
