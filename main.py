from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from datetime import datetime

app = FastAPI(title="IM Test App 2 (Provider)", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
)

APP_NAME = "TestApp2"


@app.get("/health")
def health():
    return {"app": APP_NAME, "status": "healthy", "timestamp": datetime.now().isoformat()}


@app.get("/info")
def info():
    return {"app": APP_NAME, "timestamp": datetime.now().isoformat()}


@app.get("/ui", response_class=HTMLResponse)
def ui():
    html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>TestApp2 — Service Provider</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }

    body {
      font-family: 'Segoe UI', system-ui, sans-serif;
      background: #0f172a;
      color: #e2e8f0;
      min-height: 100vh;
      padding: 24px;
    }

    header {
      display: flex;
      align-items: center;
      gap: 16px;
      margin-bottom: 32px;
      padding-bottom: 20px;
      border-bottom: 1px solid #1e293b;
    }
    .app-badge {
      background: #22c55e;
      color: #0f172a;
      font-size: 11px;
      font-weight: 700;
      letter-spacing: .08em;
      text-transform: uppercase;
      padding: 4px 10px;
      border-radius: 20px;
    }
    header h1 { font-size: 22px; font-weight: 700; }
    header p  { font-size: 13px; color: #64748b; margin-top: 2px; }

    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
      gap: 20px;
    }

    .card {
      background: #1e293b;
      border: 1px solid #334155;
      border-radius: 12px;
      padding: 20px;
    }
    .card-title {
      font-size: 13px;
      font-weight: 600;
      color: #94a3b8;
      text-transform: uppercase;
      letter-spacing: .06em;
      margin-bottom: 16px;
      display: flex;
      align-items: center;
      gap: 8px;
    }
    .dot { width: 8px; height: 8px; border-radius: 50%; background: #22c55e; }

    .endpoint-row {
      display: flex;
      align-items: center;
      gap: 10px;
      background: #0f172a;
      border: 1px solid #334155;
      border-radius: 8px;
      padding: 10px 14px;
      margin-bottom: 8px;
    }
    .method-badge {
      font-size: 10px;
      font-weight: 700;
      padding: 3px 8px;
      border-radius: 5px;
      background: #1d4ed8;
      color: #bfdbfe;
      font-family: monospace;
      min-width: 36px;
      text-align: center;
    }
    .ep-path {
      font-family: monospace;
      font-size: 13px;
      color: #f8fafc;
      flex: 1;
    }
    .ep-desc { font-size: 11px; color: #64748b; }

    .btn {
      padding: 7px 14px;
      border-radius: 7px;
      border: none;
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
      transition: opacity .15s;
    }
    .btn:hover    { opacity: .85; }
    .btn-green    { background: #22c55e; color: #0f172a; }
    .btn-full     { width: 100%; padding: 10px; font-size: 13px; margin-top: 4px; }

    .response-box {
      background: #020817;
      border: 1px solid #334155;
      border-radius: 8px;
      padding: 14px;
      min-height: 140px;
      font-family: 'Cascadia Code', 'Fira Code', monospace;
      font-size: 13px;
      line-height: 1.7;
      white-space: pre-wrap;
      overflow-x: auto;
      color: #94a3b8;
      margin-top: 12px;
    }

    .status-pill {
      display: inline-block;
      padding: 2px 10px;
      border-radius: 20px;
      font-size: 11px;
      font-weight: 700;
    }
    .pill-200 { background: #14532d; color: #4ade80; }
    .pill-err { background: #450a0a; color: #f87171; }

    .spinner {
      display: inline-block;
      width: 12px; height: 12px;
      border: 2px solid #334155;
      border-top-color: #22c55e;
      border-radius: 50%;
      animation: spin .7s linear infinite;
      vertical-align: middle;
      margin-right: 4px;
    }
    @keyframes spin { to { transform: rotate(360deg); } }

    .meta-row {
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 12px;
      color: #64748b;
      margin-bottom: 6px;
    }

    .notice {
      background: #1e293b;
      border: 1px solid #334155;
      border-left: 3px solid #22c55e;
      border-radius: 8px;
      padding: 14px 16px;
      font-size: 13px;
      color: #94a3b8;
      margin-bottom: 20px;
      line-height: 1.6;
    }
    .notice strong { color: #e2e8f0; }
  </style>
</head>
<body>

<header>
  <div>
    <div style="display:flex;align-items:center;gap:10px;">
      <h1>TestApp2</h1>
      <span class="app-badge">Provider</span>
    </div>
    <p>Service Provider &mdash; exposes endpoints consumed via the IM gateway</p>
  </div>
</header>

<div class="notice">
  <strong>How this app is reached:</strong>
  Requests arrive from <code>SS2 (port 8001)</code> which forwards them from <code>SS1 (port 8000)</code>
  which received them from <code>TestApp1 (port 7001)</code>.
  This app is never called directly in production — only through the gateway chain.
</div>

<div class="grid">

  <!-- Health card -->
  <div class="card">
    <div class="card-title"><span class="dot"></span>Health Check</div>

    <div class="endpoint-row">
      <span class="method-badge">GET</span>
      <div>
        <div class="ep-path">/health</div>
        <div class="ep-desc">Service code: APP2_HEALTH</div>
      </div>
    </div>

    <button class="btn btn-green btn-full" onclick="callEndpoint('health', this)">
      Call /health
    </button>

    <div id="meta-health" class="meta-row" style="margin-top:10px;"></div>
    <div class="response-box" id="resp-health">
<span style="color:#334155">// Response will appear here.</span>
    </div>
  </div>

  <!-- Info card -->
  <div class="card">
    <div class="card-title"><span class="dot"></span>App Info</div>

    <div class="endpoint-row">
      <span class="method-badge">GET</span>
      <div>
        <div class="ep-path">/info</div>
        <div class="ep-desc">Service code: APP2_INFO</div>
      </div>
    </div>

    <button class="btn btn-green btn-full" onclick="callEndpoint('info', this)">
      Call /info
    </button>

    <div id="meta-info" class="meta-row" style="margin-top:10px;"></div>
    <div class="response-box" id="resp-info">
<span style="color:#334155">// Response will appear here.</span>
    </div>
  </div>

</div>

<script>
  async function callEndpoint(ep, btn) {
    const box  = document.getElementById('resp-' + ep);
    const meta = document.getElementById('meta-' + ep);
    const orig = btn.innerHTML;

    btn.disabled = true;
    btn.innerHTML = '<span class="spinner"></span> Calling...';
    box.innerHTML  = '<span style="color:#334155">// Waiting for response...</span>';
    meta.innerHTML = '';

    const t0 = performance.now();

    try {
      const r    = await fetch('/' + ep);
      const data = await r.json();
      const ms   = Math.round(performance.now() - t0);
      const cls  = r.ok ? 'pill-200' : 'pill-err';

      meta.innerHTML = `
        <span class="status-pill ${cls}">HTTP ${r.status}</span>
        <span>${ms} ms</span>
        <span>${new Date().toLocaleTimeString()}</span>`;

      box.innerHTML = syntaxHL(JSON.stringify(data, null, 2));

    } catch(e) {
      meta.innerHTML = `<span class="status-pill pill-err">ERROR</span>`;
      box.textContent = e.message;
    } finally {
      btn.disabled = false;
      btn.innerHTML = orig;
    }
  }

  function syntaxHL(json) {
    return json
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/("(\\u[a-zA-Z0-9]{4}|\\[^u]|[^\\"])*"(\s*:)?|\b(true|false|null)\b|-?\d+(?:\.\d*)?(?:[eE][+\-]?\d+)?)/g, m => {
        let cls = 'color:#a3e635';
        if (/^"/.test(m)) {
          cls = /:$/.test(m) ? 'color:#7dd3fc' : 'color:#fde68a';
        } else if (/true|false/.test(m)) {
          cls = 'color:#f0abfc';
        } else if (/null/.test(m)) {
          cls = 'color:#94a3b8';
        }
        return `<span style="${cls}">${m}</span>`;
      });
  }
</script>
</body>
</html>"""
    return HTMLResponse(content=html)


if __name__ == "__main__":
    import uvicorn
    print("=" * 50)
    print("  IM Test App 2 (Provider)  |  port 7002")
    print("=" * 50)
    print("  UI  : http://localhost:7002/ui")
    print("  API : GET /health")
    print("        GET /info")
    print("=" * 50)
    uvicorn.run(app, host="0.0.0.0", port=7002)
