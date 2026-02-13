import requests
import json

url = "https://mapi.dtradio.com.cn/api/v1/channel.php"
output_file = "/data/dtradio.json"

resp = requests.get(url)
resp.encoding = 'utf-8'
channels = resp.json()

result = []

for ch in channels:
    # 播放地址优先取 channel_stream[0].m3u8，如果没有则用 m3u8
    if ch.get("channel_stream") and len(ch["channel_stream"]) > 0:
        stream_url = ch["channel_stream"][0].get("m3u8", "")
    else:
        stream_url = ch.get("m3u8", "")

    # logo
    logo_host = ch.get("logo", {}).get("square", {}).get("host", "")
    logo_file = ch.get("logo", {}).get("square", {}).get("filename", "")
    logo_url = logo_host + logo_file if logo_host or logo_file else ""

    result.append({
        "name": ch.get("name", ""),
        "url": stream_url,
        "group": "DTRadio",
        "logo": logo_url,
        "resolution": "SD",
        "epg": ch.get("name", "")
    })

with open(output_file, "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=2)

print(f"DTRadio JSON 生成完成，共 {len(result)} 条频道")