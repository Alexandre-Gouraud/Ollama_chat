import sys
from pathlib import Path
STAR = ('<path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21'
        'l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"></path>'
        '<path d="M5 3v4"></path><path d="M3 5h4"></path><path d="M21 17v4"></path><path d="M19 19h4"></path>')
TXT = {
  "en": dict(lang="en", l1="Your local AI chat,", l2="open source and private",
             sub="Web UI for Ollama · conversations in MongoDB · runs on your machine",
             pills=["MIT", "v1.2.0", "Docker", "FR / EN"], url="localhost:3000/en"),
  "fr": dict(lang="fr", l1="Ton chat IA local,", l2="open source et privé",
             sub="Interface web pour Ollama · conversations dans MongoDB · tout tourne chez toi",
             pills=["MIT", "v1.2.0", "Docker", "FR / EN"], url="localhost:3000/fr"),
}
def body(lang, img, uid):
    t = TXT[lang]
    pills = "".join(
        f'<span style="display: inline-flex; align-items: center; gap: 8px; padding: 8px 16px; border-radius: 999px; '
        f'border: 1px solid rgba(255,255,255,0.14); background: rgba(21,21,27,0.8); color: #ededf2; font-size: 20px; font-weight: 600">'
        f'<span style="width: 8px; height: 8px; border-radius: 50%; background: linear-gradient(135deg, #ef4444, #8b5cf6)"></span>{p}</span>'
        for p in t["pills"])
    return f'''<div style="position: relative; width: 1200px; height: 630px; overflow: hidden; background: #0a0a0f; color: #ededf2; font-family: Inter, ui-sans-serif, system-ui, sans-serif">
  <div style="position: absolute; width: 620px; height: 620px; left: -200px; top: -260px; border-radius: 50%; background: rgba(239,68,68,0.22); filter: blur(110px)"></div>
  <div style="position: absolute; width: 680px; height: 680px; right: -180px; bottom: -320px; border-radius: 50%; background: rgba(139,92,246,0.30); filter: blur(120px)"></div>
  <div style="position: absolute; left: 690px; top: 128px; width: 640px; border-radius: 22px; border: 1px solid rgba(255,255,255,0.14); background: #15151b; overflow: hidden; box-shadow: 0 40px 80px -30px rgba(0,0,0,0.8); transform: rotate(-2deg)">
    <div style="display: flex; align-items: center; gap: 8px; padding: 14px 18px; border-bottom: 1px solid rgba(255,255,255,0.08)">
      <span style="width: 12px; height: 12px; border-radius: 50%; background: #ef4444"></span><span style="width: 12px; height: 12px; border-radius: 50%; background: #f59e0b"></span><span style="width: 12px; height: 12px; border-radius: 50%; background: #22c55e"></span>
      <span style="margin-left: 18px; padding: 4px 14px; border-radius: 999px; background: #101015; color: #a1a1aa; font-size: 15px; font-family: ui-monospace, Menlo, monospace">{t["url"]}</span>
    </div>
    <img src="{img}" width="1000" height="452" alt="" style="display: block; width: 640px; height: 289px; object-fit: cover; object-position: left top">
  </div>
  <div style="position: absolute; left: 72px; top: 64px; width: 640px; display: flex; flex-direction: column; gap: 28px">
    <div style="display: flex; align-items: center; gap: 16px">
      <svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="url(#og-{uid})" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><defs><linearGradient id="og-{uid}" x1="0" y1="0" x2="24" y2="24" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#ef4444"></stop><stop offset="1" stop-color="#8b5cf6"></stop></linearGradient></defs>{STAR}</svg>
      <span style="font-size: 34px; font-weight: 700; letter-spacing: -0.02em; color: #f4f4f6">Ollama Chat</span>
    </div>
    <h1 style="margin: 12px 0 0; font-size: 64px; line-height: 1.04; font-weight: 800; letter-spacing: -0.035em; color: #f4f4f6">{t["l1"]}<br><span style="background: linear-gradient(135deg, #ef4444, #8b5cf6); -webkit-background-clip: text; background-clip: text; color: transparent">{t["l2"]}</span></h1>
    <p style="margin: 0; width: 560px; font-size: 24px; line-height: 1.4; color: #a1a1aa">{t["sub"]}</p>
    <div style="display: flex; gap: 10px; margin-top: 8px">{pills}</div>
  </div>
</div>'''
if __name__ == "__main__":
    out = Path(sys.argv[1])
    for lang in ("en", "fr"):
        html = f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><style>html,body{{margin:0;background:#0a0a0f}}</style></head><body>{body(lang, f"../../site/assets/img/demo-{lang}.webp", lang)}</body></html>'
        (out / f"og-{lang}.html").write_text(html, encoding="utf-8")
