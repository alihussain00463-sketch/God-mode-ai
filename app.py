import os
import urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer
import requests

API_KEY = os.environ.get("YAHAN_APNI_WORKING_API_KEY_DALEIN")
host = "generativelanguage" + "." + "googleapis" + "." + "com"
path = "/v1beta/models/gemini-3.5-flash-lite:generateContent"
url = "https://" + host + path
headers = {"x-goog-api-key": API_KEY, "Content-Type": "application/json"}

def ai_agent(role, task):
    prompt = f"Role: {role}. Task: {task}. Mukhtasir aur asaan Roman Urdu mein jawab do."
    data = {"contents": [{"parts": [{"text": prompt}]}]}
    res = requests.post(url, headers=headers, json=data).json()
    if "candidates" in res:
        return res["candidates"][0]["content"]["parts"][0]["text"].strip()
    return "AI se rabta nahi ho saka."

def ip_location(ip):
    try:
        geo = requests.get("http://" + "ip-api" + ".com/json/" + ip, timeout=5).json()
        if geo.get("status") == "success":
            return f"{geo.get('city')}, {geo.get('country')} ({geo.get('isp')})"
        return "Local/Private IP"
    except:
        return "Location check nahi ho saki"

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>God-Mode AI Cyber Defense</title>
<style>
  body { font-family: sans-serif; background: #0f172a; color: white; padding: 20px; }
  .card { background: #1e293b; padding: 15px; border-radius: 10px; margin-bottom: 15px; border-left: 5px solid #38bdf8; }
  input, button { width: 100%; padding: 12px; margin-top: 8px; border-radius: 6px; border: none; box-sizing: border-box; font-size: 16px; }
  input { background: #334155; color: white; }
  button { background: #0284c7; color: white; font-weight: bold; cursor: pointer; }
  .result { background: #020617; padding: 15px; border-radius: 8px; border: 1px solid #38bdf8; white-space: pre-wrap; margin-bottom: 20px; }
</style>
</head>
<body>
  <h2>🛡️ GOD-MODE AI CYBER DEFENSE</h2>
  RESULT_BOX
  <div class="card">
    <h3>🔮 Predictive AI + Location + Auto-Heal</h3>
    <form method="POST">
      <input type="hidden" name="action" value="predict">
      <input type="text" name="ip" placeholder="IP Address (jaise 8.8.8.8)" required>
      <input type="text" name="behavior" placeholder="Harkat / Request likhein..." required>
      <button type="submit">Analyze, Trace & Auto-Protect</button>
    </form>
  </div>
  <div class="card">
    <h3>🌐 Website Link Scanner</h3>
    <form method="POST">
      <input type="hidden" name="action" value="scan">
      <input type="text" name="site" placeholder="Website URL (jaise google.com)" required>
      <button type="submit" style="background:#059669;">Scan Website</button>
    </form>
  </div>
  <div class="card">
    <h3>⚔️ Multi-Agent AI War (Red vs Blue)</h3>
    <form method="POST">
      <input type="hidden" name="action" value="war">
      <button type="submit" style="background:#dc2626;">Start AI War Simulation</button>
    </form>
  </div>
</body>
</html>
"""

class WebAppHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML_PAGE.replace("RESULT_BOX", "").encode("utf-8"))

    def do_POST(self):
        length = int(self.headers["Content-Length"])
        post_data = urllib.parse.parse_qs(self.rfile.read(length).decode("utf-8"))
        action = post_data.get("action", [""])[0]
        
        if action == "predict":
            ip = post_data.get("ip", [""])[0]
            beh = post_data.get("behavior", [""])[0]
            loc = ip_location(ip)
            pred = ai_agent("Predictive Cyber Threat AI", f"User IP: {ip} ({loc}), Behavior: '{beh}'. Pehle HIGH RISK (BLOCKED) ya LOW RISK (SAFE) likho, phir wajah batao.")
            output = f"🌍 IP Location: {loc}\n\n🤖 AI FAISLA:\n{pred}"
            if "HIGH RISK" in pred.upper():
                patch = ai_agent("Python Security Engineer", f"Write 3 lines of Python filter code to block: {beh}")
                output += f"\n\n🩹 SELF-HEALING CODE PATCH:\n{patch}"
        elif action == "scan":
            site = post_data.get("site", [""])[0]
            if not site.startswith("http"):
                site = "https://" + site
            try:
                r = requests.get(site, timeout=5)
                output = ai_agent("Cyber Security Analyst", f"Check if this website URL looks safe or suspicious: {site} (Status: {r.status_code})")
            except:
                output = "❌ Website nahi khul saki ya link ghalat hai."
        else:
            attack = ai_agent("Red Team Hacker", "1 line ki cyber attack misaal do (SQL ya XSS).")
            defense = ai_agent("Blue Team Defender", f"Is attack ko rokne ka tareeqa batao: {attack}")
            output = f"🔴 RED TEAM ATTACK:\n{attack}\n\n🔵 BLUE TEAM DEFENSE:\n{defense}"

        res_html = f'<div class="result"><h3>📊 Live Result:</h3>{output}</div>'
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(HTML_PAGE.replace("RESULT_BOX", res_html).encode("utf-8"))

port = int(os.environ.get("PORT", 8080))
print(f"🚀 App running on port {port}")
HTTPServer(("0.0.0.0", port), WebAppHandler).serve_forever()