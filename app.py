import http.server
import socketserver

PORT = 8000
VERSION = "v1.0.9-ELITE"

HTML_CONTENT = f"""
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>IMPERIUM CORE - RESEARCH</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700&family=Rajdhani:wght@300;500&display=swap');
        
        body {{ 
            background: radial-gradient(circle, #0f172a 0%, #020617 100%); 
            color: #fff; font-family: 'Rajdhani', sans-serif; 
            display: flex; justify-content: center; align-items: center; 
            height: 100vh; margin: 0; overflow: hidden;
        }}
        
        .glass {{ 
            background: rgba(15, 23, 42, 0.6); 
            border: 1px solid rgba(0, 255, 157, 0.3); 
            padding: 40px; border-radius: 40px; 
            backdrop-filter: blur(25px); text-align: center; 
            width: 350px; position: relative;
            box-shadow: 0 0 40px rgba(0, 255, 157, 0.1);
        }}

        .logo {{ font-family: 'Orbitron', sans-serif; color: #00ff9d; font-size: 1.5rem; letter-spacing: 4px; margin-bottom: 5px; text-shadow: 0 0 10px rgba(0, 255, 157, 0.5); }}
        .ver {{ font-size: 10px; color: #475569; letter-spacing: 3px; margin-bottom: 30px; }}

        /* STATS ANIMATION */
        .stats-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 15px; margin-bottom: 30px; }}
        .stat-card {{ background: rgba(0,0,0,0.3); padding: 15px; border-radius: 20px; border: 1px solid rgba(255,255,255,0.05); }}
        .stat-label {{ font-size: 10px; color: #94a3b8; text-transform: uppercase; margin-bottom: 5px; }}
        .stat-value {{ font-size: 18px; color: #00ff9d; font-weight: bold; }}

        /* PULSE DOT */
        .pulse {{ width: 10px; height: 10px; background: #00ff9d; border-radius: 50%; display: inline-block; margin-right: 8px; box-shadow: 0 0 10px #00ff9d; animation: blink 1.5s infinite; }}
        @keyframes blink {{ 0% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} 100% {{ opacity: 1; }} }}

        .footer {{ font-size: 10px; color: #334155; margin-top: 30px; border-top: 1px solid rgba(255,255,255,0.05); padding-top: 20px; }}
    </style>
</head>
<body>
    <div class="glass">
        <div class="logo">IMPERIUM CORE</div>
        <div class="ver">SYSTEM VERSION: {VERSION}</div>
        
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-label">CPU LOAD</div>
                <div class="stat-value" id="cpu">0%</div>
            </div>
            <div class="stat-card">
                <div class="stat-label">MEMORY</div>
                <div class="stat-value" id="ram">0%</div>
            </div>
        </div>

        <div style="background: rgba(0,255,157,0.05); padding: 15px; border-radius: 20px; margin-bottom: 10px;">
            <div style="font-size: 12px; color: #94a3b8;">SYSTEM STATUS</div>
            <div style="font-size: 16px; margin-top: 5px;"><span class="pulse"></span>ENCRYPTED & LIVE</div>
        </div>

        <div class="footer">IMPERIUMSAKTI RESEARCH LAB © 2026</div>
    </div>

    <script>
        // SIMULASI DATA LIVE
        setInterval(() => {{
            document.getElementById('cpu').innerText = Math.floor(Math.random() * (45 - 12) + 12) + "%";
            document.getElementById('ram').innerText = Math.floor(Math.random() * (85 - 60) + 60) + "%";
        }}, 2000);
    </script>
</body>
</html>
"""

with open("index.html", "w") as f:
    f.write(HTML_CONTENT)

Handler = http.server.SimpleHTTPRequestHandler
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"🚀 [LAB] Core Active on Port {PORT}")
    httpd.serve_forever()
