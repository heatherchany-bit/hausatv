# generate_site.py
# This script creates the complete index.html file for Basaraken Hausa TV

html_content = """<!DOCTYPE html>
<html lang="ha">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Basaraken Hausa TV</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
    body { background-color: #0f172a; color: #f8fafc; display: flex; flex-direction: column; min-height: 100vh; }
    header { background-color: #1e293b; padding: 1rem 2rem; display: flex; justify-content: space-between; align-items: center; border-bottom: 3px solid #eab308; }
    .brand { display: flex; align-items: center; gap: 10px; font-size: 1.4rem; font-weight: bold; }
    .logo-badge { background-color: #eab308; color: #0f172a; padding: 4px 10px; border-radius: 6px; font-weight: 900; }
    main { flex: 1; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; padding: 3rem 1.5rem; }
    h1 { font-size: 2.5rem; margin-bottom: 1rem; color: #eab308; }
    p { max-width: 650px; font-size: 1.1rem; line-height: 1.6; color: #cbd5e1; margin-bottom: 1.5rem; }
    .links { display: flex; flex-wrap: wrap; gap: 15px; justify-content: center; margin-top: 1rem; }
    .btn { text-decoration: none; padding: 12px 24px; border-radius: 8px; font-weight: bold; transition: 0.2s; }
    .btn-primary { background-color: #eab308; color: #0f172a; }
    .btn-primary:hover { background-color: #ca8a04; }
    .btn-secondary { background-color: #1e293b; color: #f8fafc; border: 1px solid #334155; }
    .btn-secondary:hover { background-color: #334155; }
    footer { background-color: #1e293b; text-align: center; padding: 1.5rem; font-size: 0.9rem; color: #94a3b8; }
    footer a { color: #eab308; text-decoration: none; }
  </style>
</head>
<body>

  <header>
    <div class="brand">
      <span class="logo-badge">B</span>
      <span>Basaraken Hausa TV</span>
    </div>
    <div>🔍</div>
  </header>

  <main>
    <h1>Basaraken Hausa TV</h1>
    <p>Wannan tasha za ta rika kawo muku dadadan labarai, bidiyoyi, wakoki, da kuma karatun litattafan Hausa masu kayatarwa domin nishadantar da ku.</p>
    <p>Ga masu bukatar a tallata musu hajarsu ko wasu ayyuka, kofa a bude take.</p>
    
    <div class="links">
      <a href="https://www.youtube.com/@basarakenhausatv" target="_blank" class="btn btn-primary">▶ Watch on YouTube</a>
      <a href="https://www.facebook.com/basarakenhausatv/" target="_blank" class="btn btn-secondary">📘 Facebook Page</a>
      <a href="https://wa.me" target="_blank" class="btn btn-secondary">💬 WhatsApp: 09032832747</a>
    </div>
  </main>

  <footer>
    <p>✉ <a href="mailto:basarakenhausatv@gmail.com">basarakenhausatv@gmail.com</a></p>
  </footer>

</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as file:
    file.write(html_content)

print("index.html has been successfully generated!")
