import urllib.request
import re
import json

sample_urls = [
    "https://python.org",
    "https://python.org",
    "https://pypi.org",
    "https://python.org",
    "https://djangoproject.com",
    "https://palletsprojects.com",
    "https://tiangolo.com",
    "https://numpy.org",
    "https://pydata.org",
    "https://scikit-learn.org"
]

with open("urls.txt", "w", encoding="utf-8") as f:
    for u in sample_urls:
        f.write(u + "\n")

with open("urls.txt", "r", encoding="utf-8") as f:
    urls = [line.strip() for line in f if line.strip()]

raw_words = input("Введіть 2-3 ключові слова через пробіл (англійською): ")
keywords = raw_words.lower().split()

results = {}

for url in urls:
    print("Перевірка:", url)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        html = urllib.request.urlopen(req, timeout=10).read().decode("utf-8", errors="ignore")
        clean_text = re.sub(r"<[^>]+>", " ", html).lower()
        words = re.findall(r"\b\w+\b", clean_text)
        
        site_stats = {}
        for kw in keywords:
            site_stats[kw] = words.count(kw)
        results[url] = site_stats
    except Exception as e:
        results[url] = {"error": str(e)}

with open("keywords_stats.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=4, ensure_ascii=False)

print("Готово! Результат збережено у файл keywords_stats.json")
