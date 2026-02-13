import re
import json
import requests

# IPTV M3U URL (容器内访问 smarttv 服务)
m3u_url = "http://smarttv:5050/smart.m3u?token=123"
epg_url = "https://epg.iill.top/epg.xml"
output_file = "/data/smarttv.json"

# 抓取 M3U
resp = requests.get(m3u_url)
resp.encoding = 'utf-8'
lines = resp.text.splitlines()

result = []

for i, line in enumerate(lines):
    line = line.strip()
    if line.startswith("#EXTINF"):
        # 使用非贪婪正则匹配字段
        tvg_id_match = re.search(r'tvg-id="(.*?)"', line)
        tvg_name_match = re.search(r'tvg-name="(.*?)"', line)
        group_match = re.search(r'group-title="(.*?)"', line)
        logo_match = re.search(r'tvg-logo="(.*?)"', line)

        # 显示名在逗号后
        name = line.split(",", 1)[-1].strip() if "," in line else ""

        # 播放地址在下一行
        url = lines[i+1].strip() if i+1 < len(lines) else ""

        # 如果 M3U 字段为空，则自动填充显示名或默认值
        tvg_id = tvg_id_match.group(1) if tvg_id_match else name
        tvg_name = tvg_name_match.group(1) if tvg_name_match else name
        group = group_match.group(1) if group_match else "默认分组"
        logo = logo_match.group(1) if logo_match else ""

        result.append({
            "name": name,
            "tvg_id": tvg_id,
            "tvg_name": tvg_name,
            "group": group,
            "logo": logo,
            "url": url,
            "epg": epg_url
        })

# 输出 JSON
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=2)

print(f"生成 JSON 完成，共 {len(result)} 条频道")