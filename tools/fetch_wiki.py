import urllib.parse, subprocess, json, time, re, sys
sys.stdout.reconfigure(encoding='utf-8')

def fetch(page):
    u = ("https://wiki.biligame.com/sr/api.php?action=parse&page="
         + urllib.parse.quote(page, safe='') + "&prop=wikitext&format=json")
    for i in range(3):
        o = subprocess.run(["curl", "-s", "--max-time", "60", "-A", "Mozilla/5.0", u],
                           capture_output=True, text=True).stdout
        try:
            return json.loads(o)['parse']['wikitext']['*']
        except Exception:
            print("retry", i, repr(o[:120]))
            time.sleep(3)
    return None

for page, out in [("跃迁/3.0", "/tmp/v30.txt"), ("跃迁/4.0", "/tmp/v40.txt"), ("跃迁", "/tmp/bl.txt")]:
    w = fetch(page)
    print(page, "len", len(w) if w else None)
    if w:
        open(out, "w", encoding="utf-8").write(w)
        vs = sorted(set(re.findall(r'\|版本=([0-9.]+)', w)))
        print("  versions:", vs)
