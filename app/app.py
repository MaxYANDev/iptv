import os
import json
import requests
from flask import Flask, Response, abort

app = Flask(__name__)

# 从环境变量读取宿主机 IP
HOST_IP = os.getenv("HOST_LAN_IP", "localhost")

def load_channels():
    channels = {}
    for file in ["smarttv.json", "dtradio.json", "github.json"]:
        try:
            with open(f"/data/{file}", "r", encoding="utf-8") as f:
                data = json.load(f)
                for ch in data:
                    channels[ch["name"]] = ch
        except Exception as e:
            print(f"Failed to load {file}: {e}")
    return channels

@app.route("/iptv.m3u")
def generate_m3u():
    channels = load_channels()
    m3u_lines = ["#EXTM3U"]
    for ch in channels.values():
        m3u_lines.append(
            f'#EXTINF:-1 tvg-id="{ch.get("tvg_id","")}" tvg-name="{ch.get("tvg_name","")}" '
            f'tvg-logo="{ch.get("logo","")}" group-title="{ch.get("group","")}",{ch.get("name")}'
        )
        # 使用 HOST_IP 生成完整 URL
        m3u_lines.append(f'http://{HOST_IP}:18080/channel/{ch.get("name")}')
    return Response("\n".join(m3u_lines), mimetype="application/vnd.apple.mpegurl")

@app.route("/channel/<string:name>")
def proxy_channel(name):
    channels = load_channels()
    ch = channels.get(name)
    if not ch:
        abort(404)
    
    url = ch.get("url")
    if not url:
        abort(404)

    try:
        resp = requests.get(url, stream=True, timeout=10)
        return Response(
            resp.iter_content(chunk_size=1024),
            content_type=resp.headers.get("content-type", "application/vnd.apple.mpegurl")
        )
    except Exception as e:
        print(f"Failed to proxy {url}: {e}")
        abort(500)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)