import re
import requests
import json

m3u_url = "https://iptv-org.github.io/iptv/countries/au.m3u"
output_file = "/data/github.json"

resp = requests.get(m3u_url)
resp.encoding = 'utf-8'
lines = resp.text.splitlines()

result = []

for i, line in enumerate(lines):
    line = line.strip()
    if line.startswith("#EXTINF"):
        # 提取 tvg-logo 和 group-title
        logo_match = re.search(r'tvg-logo="(.*?)"', line)
        group_match = re.search(r'group-title="(.*?)"', line)
        # 频道名在逗号后
        name = line.split(",", 1)[-1].strip() if "," in line else ""
        # 播放地址在下一行
        url = lines[i+1].strip() if i+1 < len(lines) else ""
        result.append({
            "name": name,
            "url": url,
            "group": "Australia",
            "logo": logo_match.group(1) if logo_match else "",
            "resolution": "SD",
            "epg": name
        })

# 输出 JSON
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=2)

print(f"生成 GitHub JSON 完成，共 {len(result)} 条频道")