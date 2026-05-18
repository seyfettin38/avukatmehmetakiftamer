#!/usr/bin/env python3
"""
Av. Mehmet Akif Tamer - AS Hukuk Ofisi
Site Builder Script

JSON dosyalarındaki içerikleri okuyup tüm HTML sayfaları üretir.
GitHub Actions her commit'te bunu otomatik çalıştırır.
"""
import json
import os
import sys
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).parent.parent
DATA = ROOT / 'data'
OUT = ROOT

def load_json(path):
    with open(DATA / path, encoding='utf-8') as f:
        return json.load(f)

# ============ ANA VERİLER ============
ILETISIM = load_json('ayarlar/iletisim.json')
HAKKIMDA = load_json('ayarlar/hakkimda.json')
ANASAYFA = load_json('ayarlar/anasayfa.json')
YORUMLAR = load_json('yorumlar.json')['liste']
SSS = load_json('sss.json')['liste']
SUREC = load_json('surec.json')

# Hizmetler ve blog
HIZMETLER = []
for f in sorted((DATA / 'hizmetler').glob('*.json')):
    HIZMETLER.append(json.loads(f.read_text(encoding='utf-8')))
HIZMETLER.sort(key=lambda x: x.get('sira', '99'))

BLOG = []
for f in sorted((DATA / 'blog').glob('*.json'), reverse=True):
    BLOG.append(json.loads(f.read_text(encoding='utf-8')))

# ============ İKONLAR ============
ICONS = {
    "users": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>',
    "briefcase": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/></svg>',
    "grid": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2"/><line x1="3" y1="9" x2="21" y2="9"/><line x1="9" y1="21" x2="9" y2="9"/></svg>',
    "home": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>',
    "package": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/><polyline points="3.27 6.96 12 12.01 20.73 6.96"/><line x1="12" y1="22.08" x2="12" y2="12"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
    "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>',
    "whatsapp": '<svg viewBox="0 0 24 24" style="fill:currentColor;stroke:none"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.71.306 1.263.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893A11.821 11.821 0 0 0 20.464 3.488"/></svg>',
    "caret": '<svg class="caret" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="6 9 12 15 18 9"/></svg>',
    "send": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="22" y1="2" x2="11" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/></svg>',
    "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg>',
    "shield-check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>',
    "scale": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3v18M5 9l-3 6h6M19 9l3 6h-6M2 15a3 3 0 0 0 6 0M16 15a3 3 0 0 0 6 0M8 22h8"/></svg>',
    "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>',
    "star": '<svg viewBox="0 0 24 24" fill="currentColor"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>',
    "edu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg>',
    "cal": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="4" width="18" height="18" rx="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>',
    "activity": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>',
}

def rel(href, depth=0):
    if href.startswith(('http', 'mailto', 'tel', '#', 'data:')):
        return href
    return '../' * depth + href

def asset(path, depth=0):
    return rel('assets/' + path, depth)

# ============ HTML PARÇALARI ============

def build_head(title, description, depth=0):
    canonical = f"https://{ILETISIM['domain']}/"
    return f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=5.0" />
<meta name="theme-color" content="#0B1F3A" />
<title>{title}</title>
<meta name="description" content="{description}" />
<meta name="keywords" content="kayseri avukat, mehmet akif tamer, as hukuk ofisi, kayseri boşanma avukatı, kayseri ceza avukatı, kocasinan avukat, kayseri hukuk bürosu" />
<meta name="author" content="{ILETISIM['avukat_adi']}" />
<meta name="robots" content="index, follow" />
<meta property="og:title" content="{title}" />
<meta property="og:description" content="{description}" />
<meta property="og:type" content="website" />
<meta property="og:locale" content="tr_TR" />
<meta property="og:site_name" content="{ILETISIM['avukat_adi']} | {ILETISIM['ofis_adi']}" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='10' fill='%230B1F3A'/><text x='50%25' y='54%25' text-anchor='middle' font-family='Georgia,serif' font-size='34' font-weight='700' fill='%23B8985A' dominant-baseline='middle'>{ILETISIM['logo_harf']}</text></svg>" />
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@300;400;500;600;700&family=Manrope:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{asset('style.css', depth)}" />
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "Attorney",
  "name": "{ILETISIM['avukat_adi']}",
  "alternateName": "{ILETISIM['ofis_adi']}",
  "image": "https://{ILETISIM['domain']}/assets/akif.webp",
  "telephone": "{ILETISIM['telefon_link']}",
  "email": "{ILETISIM['email']}",
  "url": "https://{ILETISIM['domain']}",
  "address": {{
    "@type": "PostalAddress",
    "streetAddress": "Boğaziçi Plaza A Blok Kat:1 No:3, Barbaros Mah. Ziya Sk.",
    "addressLocality": "Kocasinan",
    "addressRegion": "Kayseri",
    "postalCode": "38000",
    "addressCountry": "TR"
  }},
  "openingHours": "Mo-Fr 09:00-17:30",
  "priceRange": "$$",
  "areaServed": "Kayseri"
}}
</script>
</head>
<body>
'''

def build_topbar():
    return f'''<div class="topbar">
  <div class="container">
    <div class="left">
      <span>{ICONS['phone']}<a href="tel:{ILETISIM['telefon_link']}" style="color:inherit;text-decoration:none">{ILETISIM['telefon_goster']}</a></span>
      <span>{ICONS['pin']}Boğaziçi Plaza · Kocasinan / Kayseri</span>
      <span>{ICONS['clock']}{ILETISIM['calisma_saatleri']}</span>
    </div>
    <div class="right">
      <a href="https://wa.me/{ILETISIM['whatsapp']}" target="_blank" rel="noopener">WhatsApp</a>
      <a href="mailto:{ILETISIM['email']}">E-Posta</a>
    </div>
  </div>
</div>
'''

def build_nav(depth=0, current=''):
    # Hizmetler dropdown
    dd_items = ""
    for h in HIZMETLER:
        ikon_svg = ICONS.get(h['ikon'], ICONS['scale'])
        dd_items += f'''<a href="{rel('hizmetler/' + h['slug'] + '.html', depth)}">
          <div class="di">{ikon_svg}</div>
          <div><div class="dt">{h['baslik']}</div><div class="dd">{h['kisa_aciklama'][:60]}...</div></div>
        </a>'''
    
    active_h = 'active' if current == 'hizmetler' else ''
    active_a = 'active' if current == 'anasayfa' else ''
    active_hk = 'active' if current == 'hakkimda' else ''
    active_b = 'active' if current == 'blog' else ''
    active_i = 'active' if current == 'iletisim' else ''
    
    return f'''<nav class="nav" id="nav">
  <div class="container inner">
    <a href="{rel('index.html', depth)}" class="brand" aria-label="Anasayfa">
      <span class="mark"><span>{ILETISIM['logo_harf']}</span></span>
      <span class="text">
        <span class="name">{ILETISIM['avukat_adi']}</span>
        <span class="sub">{ILETISIM['ofis_adi']} · {ILETISIM['sehir']}</span>
      </span>
    </a>
    <button class="menu-toggle" id="menuToggle" aria-label="Menü"><span></span><span></span><span></span></button>
    <div class="menu-overlay" id="menuOverlay"></div>
    <div class="menu" id="menu">
      <a href="{rel('index.html', depth)}" class="{active_a}">Anasayfa</a>
      <a href="{rel('hakkimda.html', depth)}" class="{active_hk}">Hakkımda</a>
      <div class="dropdown {active_h}">
        <a href="{rel('hizmetler.html', depth)}">Hizmetler {ICONS['caret']}</a>
        <div class="dropdown-menu">{dd_items}</div>
      </div>
      <a href="{rel('blog.html', depth)}" class="{active_b}">Blog</a>
      <a href="{rel('iletisim.html', depth)}" class="{active_i}">İletişim</a>
      <a href="{rel('iletisim.html', depth)}" class="cta-btn gold">Randevu Al {ICONS['arrow']}</a>
    </div>
  </div>
</nav>
'''

def build_footer(depth=0):
    return f'''<footer class="footer">
  <div class="container">
    <div class="footer-grid">
      <div class="f-col">
        <div class="f-brand-text">{ILETISIM['avukat_adi']}</div>
        <div class="f-brand-role">{ILETISIM['ofis_adi']} · {ILETISIM['sehir']}</div>
        <p>{ILETISIM['sehir']} Kocasinan'da bireysel ve kurumsal müvekkillerimize hukukun pek çok alanında danışmanlık ve dava takibi hizmeti sunuyoruz.</p>
        <div class="f-socials">
          <a href="tel:{ILETISIM['telefon_link']}" aria-label="Telefon">{ICONS['phone']}</a>
          <a href="https://wa.me/{ILETISIM['whatsapp']}" target="_blank" rel="noopener" aria-label="WhatsApp">{ICONS['whatsapp']}</a>
          <a href="mailto:{ILETISIM['email']}" aria-label="E-Posta">{ICONS['mail']}</a>
          <a href="{ILETISIM['harita_url']}" target="_blank" rel="noopener" aria-label="Konum">{ICONS['pin']}</a>
        </div>
      </div>
      <div class="f-col">
        <h5>Site Haritası</h5>
        <a href="{rel('index.html', depth)}">Anasayfa</a>
        <a href="{rel('hakkimda.html', depth)}">Hakkımda</a>
        <a href="{rel('hizmetler.html', depth)}">Hizmetler</a>
        <a href="{rel('blog.html', depth)}">Blog</a>
        <a href="{rel('iletisim.html', depth)}">İletişim</a>
      </div>
      <div class="f-col">
        <h5>Uzmanlık Alanları</h5>
        {''.join(f'<a href="{rel("hizmetler/" + h["slug"] + ".html", depth)}">{h["baslik"]}</a>' for h in HIZMETLER)}
      </div>
      <div class="f-col">
        <h5>İletişim</h5>
        <p style="margin-bottom:10px"><strong style="color:#fff;">{ILETISIM['avukat_adi']}</strong></p>
        <p>{ILETISIM['adres_1']}<br/>{ILETISIM['adres_2']}<br/>{ILETISIM['adres_3']}<br/>{ILETISIM['adres_4']}</p>
        <p style="margin-top:14px"><a href="tel:{ILETISIM['telefon_link']}" style="color:var(--gold-2); padding: 0; display: inline">{ILETISIM['telefon_goster']}</a></p>
        <p><a href="mailto:{ILETISIM['email']}" style="padding: 0; display: inline">{ILETISIM['email']}</a></p>
      </div>
    </div>
    <div class="f-bottom">
      <div>© {datetime.now().year} {ILETISIM['avukat_adi']} — Tüm hakları saklıdır.</div>
      <div><a href="{rel('iletisim.html', depth)}">KVKK & Gizlilik</a></div>
    </div>
    <p class="f-disclaimer">Bu internet sitesi, Türkiye Barolar Birliği Reklam Yasağı Yönetmeliği ve Avukatlık Kanunu hükümlerine uygun olarak yalnızca bilgilendirme amacıyla hazırlanmıştır. Sitedeki içerikler hukuki görüş niteliği taşımaz; somut bir uyuşmazlık için mutlaka avukatınızla görüşmeniz önerilir.</p>
    <div class="dev-credit">Tasarım & geliştirme: <a href="#" rel="noopener">Seyfettin Gök</a></div>
  </div>
</footer>

<a href="https://wa.me/{ILETISIM['whatsapp']}?text=Merhaba,%20hukuki%20bir%20konuda%20danışmak%20istiyorum." target="_blank" rel="noopener" class="fab-wa" aria-label="WhatsApp ile yazışın">
  {ICONS['whatsapp']}
  <span class="tip">WhatsApp ile sorun</span>
</a>

<script src="{asset('script.js', depth)}"></script>
</body>
</html>
'''

def cta_band(depth=0):
    return f'''<section class="cta-band">
  <div class="container">
    <div>
      <h2>Hukuki sürecinizi <span class="italic">birlikte</span> planlayalım.</h2>
      <p>Dosyanızı kısa bir görüşmeyle değerlendirelim. WhatsApp veya telefonla ulaşmanız yeterli; mahremiyet esasen korunur.</p>
    </div>
    <div class="ctas">
      <a href="https://wa.me/{ILETISIM['whatsapp']}?text=Merhaba,%20hukuki%20bir%20konuda%20danışmak%20istiyorum." target="_blank" rel="noopener" class="cta-btn gold lg">WhatsApp ile Yaz {ICONS['arrow']}</a>
      <a href="tel:{ILETISIM['telefon_link']}" class="cta-btn ghost lg" style="color:var(--cream);border-color:rgba(244,240,232,0.3)">Hemen Ara</a>
    </div>
  </div>
</section>
'''

def render_icerik(icerik):
    """Hizmet veya blog içeriğini HTML'e çevirir"""
    html = ""
    for blok in icerik:
        t = blok['tip']
        if t == 'h2': html += f"<h2>{blok['metin']}</h2>"
        elif t == 'h3': html += f"<h3>{blok['metin']}</h3>"
        elif t == 'p': html += f"<p>{blok['metin']}</p>"
        elif t == 'list':
            items = "".join(f"<li>{o}</li>" for o in blok['ogeler'])
            html += f"<ul>{items}</ul>"
        elif t == 'callout': html += f'<div class="callout">{blok["metin"]}</div>'
        elif t == 'info': html += f'<div class="info-box"><h4>{blok["baslik"]}</h4><p>{blok["metin"]}</p></div>'
    return html

# ============ SAYFA BUILDERS ============

def build_index():
    depth = 0
    head = build_head(
        f"{ILETISIM['avukat_adi']} | {ILETISIM['ofis_adi']} — Kayseri Avukatlık",
        f"{ILETISIM['avukat_adi']} - {ILETISIM['ofis_adi']}. Kayseri Kocasinan'da ceza, aile, iş, icra, gayrimenkul ve ticaret hukuku alanlarında profesyonel avukatlık hizmeti.",
        depth
    )
    
    # HERO
    stat_html = ""
    for s in ANASAYFA['istatistikler']:
        stat_html += f'<div class="hero-stat"><div class="num">{s["rakam"]}<span class="plus">{s["ek"]}</span></div><div class="label">{s["etiket"]}</div></div>'
    
    hero = f'''<header class="hero">
  <div class="hero-bg-text" aria-hidden="true">Lex</div>
  <div class="container">
    <div class="hero-grid">
      <div class="hero-text">
        <div class="hero-eyebrow">{ANASAYFA['hero_eyebrow']}</div>
        <h1>{ANASAYFA['hero_baslik']}</h1>
        <p class="lead">{ANASAYFA['hero_aciklama']}</p>
        <div class="hero-ctas">
          <a href="iletisim.html" class="cta-btn">{ANASAYFA['hero_cta_1']} {ICONS['arrow']}</a>
          <a href="https://wa.me/{ILETISIM['whatsapp']}?text=Merhaba,%20hukuki%20bir%20konuda%20danışmak%20istiyorum." target="_blank" rel="noopener" class="cta-btn ghost">{ICONS['whatsapp']} {ANASAYFA['hero_cta_2']}</a>
        </div>
        <div class="hero-stats">{stat_html}</div>
      </div>
      <div class="hero-visual">
        <div class="portrait-wrap">
          <div class="portrait-deco-ring-2" aria-hidden="true"></div>
          <div class="portrait-deco-ring" aria-hidden="true"></div>
          <div class="portrait-bg-blob" aria-hidden="true"></div>
          <div class="portrait">
            <img src="{HAKKIMDA['foto']}" alt="{ILETISIM['avukat_adi']} portresi" loading="eager" />
          </div>
          <div class="badge-float b1" aria-hidden="true">
            <div class="icon-wrap">{ICONS['shield-check']}</div>
            <div class="info"><div class="t">{ILETISIM['baro']}</div><div class="v">Kayıtlı Avukat</div></div>
          </div>
          <div class="badge-float b2" aria-hidden="true">
            <div class="icon-wrap">{ICONS['scale']}</div>
            <div class="info"><div class="t">Etik & Şeffaf</div><div class="v">Hukuk Anlayışı</div></div>
          </div>
        </div>
      </div>
    </div>
  </div>
</header>'''

    # HAKKIMDA özet
    biyo_html = "".join(f"<p>{p}</p>" for p in HAKKIMDA['biyografi'][:2])
    ozellikler_html = ""
    for o in HAKKIMDA['ozellikler']:
        ikon = ICONS.get(o.get('ikon', 'shield-check'), ICONS['shield-check'])
        ozellikler_html += f'''<div class="about-feature"><div class="ic">{ikon}</div><h4>{o['baslik']}</h4><p>{o['aciklama']}</p></div>'''
    
    about = f'''<section class="section about" id="hakkimda">
  <div class="container">
    <div class="about-grid">
      <div class="about-visual reveal">
        <div class="about-card">
          <div class="signature">{ILETISIM['avukat_kisa']}</div>
          <div class="role">{HAKKIMDA['pozisyon']}</div>
          <div class="divider"></div>
          <div class="meta-row">{ICONS['edu']}
            <div><div class="k">Eğitim</div><div class="v">{HAKKIMDA['egitim']}</div></div>
          </div>
          <div class="meta-row">{ICONS['cal']}
            <div><div class="k">Çalışma Saatleri</div><div class="v">{ILETISIM['calisma_gunleri_detay']}</div></div>
          </div>
          <div class="meta-row">{ICONS['pin']}
            <div><div class="k">Büro</div><div class="v">{ILETISIM['adres_tek']}</div></div>
          </div>
          <div class="meta-row">{ICONS['phone']}
            <div><div class="k">İletişim</div><div class="v">{ILETISIM['telefon_goster']}</div></div>
          </div>
        </div>
        <div class="about-quote">{HAKKIMDA['alinti']}</div>
      </div>
      <div class="about-text reveal delay-1">
        <div class="section-eyebrow">Hakkımda</div>
        <h3>Hukukun her aşamasında <em style="font-style:italic;color:var(--gold)">titiz, çözüm odaklı</em> ve müvekkil yararını gözeten bir yaklaşım.</h3>
        {biyo_html}
        <div class="about-features">{ozellikler_html}</div>
        <a href="hakkimda.html" class="cta-btn" style="margin-top:30px">Daha Fazla Bilgi {ICONS['arrow']}</a>
      </div>
    </div>
  </div>
</section>'''

    # HİZMETLER (anasayfada özet)
    cards_html = ""
    for i, h in enumerate(HIZMETLER):
        delay = f" delay-{(i%3)+1}" if (i%3) else ""
        lst_html = "".join(f"<li>{l}</li>" for l in h['alt_basliklar'][:4])
        ikon = ICONS.get(h['ikon'], ICONS['scale'])
        cards_html += f'''<a class="service-card reveal{delay}" href="hizmetler/{h['slug']}.html">
          <span class="s-num">{h['sira']}</span>
          <div class="s-icon-wrap">{ikon}</div>
          <h3 class="s-title">{h['baslik']}</h3>
          <p class="s-desc">{h['kisa_aciklama']}</p>
          <ul class="s-list">{lst_html}</ul>
          <span class="s-link">Detayları İncele {ICONS['arrow']}</span>
        </a>'''
    
    services = f'''<section class="section services" id="hizmetler">
  <div class="container">
    <div class="section-head reveal">
      <div class="section-eyebrow">Uzmanlık Alanları</div>
      <h2 class="section-title">{ANASAYFA['hizmetler_baslik']}</h2>
      <p class="section-desc">{ANASAYFA['hizmetler_aciklama']}</p>
    </div>
    <div class="services-grid">{cards_html}</div>
  </div>
</section>'''

    # SÜREÇ
    surec_steps = ""
    for i, s in enumerate(SUREC['liste']):
        delay = f" delay-{i}" if i else ""
        surec_steps += f'''<div class="process-step reveal{delay}"><div class="p-num">{s['numara']}<small>· Adım</small></div><div class="p-title">{s['baslik']}</div><p class="p-desc">{s['aciklama']}</p></div>'''
    
    process = f'''<section class="section process">
  <div class="container">
    <div class="section-head reveal">
      <div class="section-eyebrow">Çalışma Süreci</div>
      <h2 class="section-title">{SUREC['baslik']}</h2>
      <p class="section-desc">{SUREC['aciklama']}</p>
    </div>
    <div class="process-grid">{surec_steps}</div>
  </div>
</section>'''

    # YORUMLAR
    stars = ICONS['star'] * 5
    t_html = ""
    for i, y in enumerate(YORUMLAR):
        delay = f" delay-{(i%3)+1}" if (i%3) else ""
        stars_html = ICONS['star'] * y['yildiz']
        t_html += f'''<article class="t-card reveal{delay}">
          <div class="quote-mark">"</div>
          <div class="t-stars">{stars_html}</div>
          <p class="t-text">{y['metin']}</p>
          <div class="t-author">
            <div class="t-avatar">{y['avatar']}</div>
            <div class="t-meta"><div class="n">{y['isim']}</div><div class="r">{y['konu']}</div></div>
          </div>
        </article>'''
    
    testimonials = f'''<section class="section testimonials">
  <div class="container">
    <div class="section-head reveal">
      <div class="section-eyebrow">Müvekkil Yorumları</div>
      <h2 class="section-title">Hakkımızda neler <span class="italic">söylediler</span>?</h2>
      <p class="section-desc">Sürecin sonunda kalan, davadan çok güvendir. Müvekkillerimizin geri bildirimleri çalışma anlayışımızın doğrulanmasıdır.</p>
    </div>
    <div class="t-grid">{t_html}</div>
  </div>
</section>'''

    # BLOG (ilk 3)
    patterns = [
        '<svg class="b-cover-pattern" viewBox="0 0 200 180" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="xMidYMid slice"><defs><pattern id="p1" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="rgba(184,152,90,0.25)"/></pattern></defs><rect width="200" height="180" fill="url(#p1)"/></svg>',
        '<svg class="b-cover-pattern" viewBox="0 0 200 180" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg"><g stroke="rgba(184,152,90,0.18)" fill="none" stroke-width="1"><line x1="0" y1="0" x2="200" y2="180"/><line x1="0" y1="36" x2="200" y2="216"/><line x1="0" y1="-36" x2="200" y2="144"/><line x1="0" y1="72" x2="200" y2="252"/></g></svg>',
        '<svg class="b-cover-pattern" viewBox="0 0 200 180" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="rgba(184,152,90,0.16)"><circle cx="100" cy="90" r="30"/><circle cx="100" cy="90" r="50"/><circle cx="100" cy="90" r="70"/><circle cx="100" cy="90" r="90"/></g></svg>',
    ]
    blog_html = ""
    for i, b in enumerate(BLOG[:3]):
        delay = f" delay-{i}" if i else ""
        ikon_svg = ICONS.get(b['ikon'], ICONS['doc']).replace('<svg ', '<svg class="icon" ')
        blog_html += f'''<a class="b-card reveal{delay}" href="blog/{b['slug']}.html">
          <div class="b-cover">
            <div class="b-cover-art"></div>
            {patterns[i]}
            <span class="b-cat">{b['kategori']}</span>
            {ikon_svg}
          </div>
          <div class="b-body">
            <div class="b-date">{b['tarih_goster']}</div>
            <h3 class="b-title">{b['baslik']}</h3>
            <p class="b-excerpt">{b['ozet']}</p>
            <span class="b-read">Yazıyı Oku</span>
          </div>
        </a>'''
    
    blog = f'''<section class="section blog">
  <div class="container">
    <div class="blog-head reveal">
      <div class="left">
        <div class="section-eyebrow">Hukuk Günlüğü</div>
        <h2 class="section-title">Güncel <span class="italic">hukuki rehberler</span></h2>
        <p class="section-desc">Mevzuat değişiklikleri, sık karşılaşılan sorular ve dikkat edilmesi gereken hususlar için kısa ve sade bilgilendirme yazıları.</p>
      </div>
      <a href="blog.html" class="cta-btn ghost">Tüm Yazılar {ICONS['arrow']}</a>
    </div>
    <div class="blog-grid">{blog_html}</div>
  </div>
</section>'''

    html = head + build_topbar() + build_nav(depth, 'anasayfa') + hero + about + services + process + testimonials + blog + cta_band(depth) + build_footer(depth)
    (OUT / 'index.html').write_text(html, encoding='utf-8')
    print(f"✓ index.html ({len(html):,} byte)")


# ÇALIŞTIR
print("=" * 60)
print(f"AS Hukuk Ofisi - Site Builder")
print(f"Avukat: {ILETISIM['avukat_adi']}")
print(f"Ofis: {ILETISIM['ofis_adi']}")
print(f"Domain: {ILETISIM['domain']}")
print(f"Hizmet sayısı: {len(HIZMETLER)}")
print(f"Blog yazısı: {len(BLOG)}")
print(f"Yorum: {len(YORUMLAR)}")
print(f"SSS: {len(SSS)}")
print("=" * 60)

build_index()
print(f"\n✅ Anasayfa hazır")


# ============ HAKKIMDA SAYFASI ============
def build_hakkimda():
    depth = 0
    head = build_head(
        f"Hakkımda | {ILETISIM['avukat_adi']} — {ILETISIM['sehir']}",
        f"{ILETISIM['avukat_adi']} hakkında detaylı bilgi: {HAKKIMDA['universite']} Hukuk Fakültesi {HAKKIMDA['mezuniyet_yili']} mezunu, {ILETISIM['baro']} kayıtlı avukat.",
        depth
    )
    
    page_hero = f"""<section class="page-hero">
  <div class="page-hero-bg" aria-hidden="true">M</div>
  <div class="container">
    <div class="breadcrumb">
      <a href="index.html">Anasayfa</a><span class="sep">/</span><span class="now">Hakkımda</span>
    </div>
    <h1>Hukukun her aşamasında <span class="italic">titiz</span> ve <span class="gold">çözüm odaklı</span> bir yaklaşım.</h1>
    <p>{HAKKIMDA['kisa_tanitim']}</p>
  </div>
</section>"""
    
    biyo_html = "".join(f"<p>{p}</p>" for p in HAKKIMDA['biyografi'])
    ozellikler_html = ""
    for o in HAKKIMDA['ozellikler']:
        ikon = ICONS.get(o.get('ikon', 'shield-check'), ICONS['shield-check'])
        ozellikler_html += f"""<div class="about-feature"><div class="ic">{ikon}</div><h4>{o['baslik']}</h4><p>{o['aciklama']}</p></div>"""
    
    about = f"""<section class="section about">
  <div class="container">
    <div class="about-grid">
      <div class="about-visual reveal">
        <div class="portrait-wrap" style="max-width: 380px; margin: 0 auto 30px">
          <div class="portrait-deco-ring-2" aria-hidden="true"></div>
          <div class="portrait-deco-ring" aria-hidden="true"></div>
          <div class="portrait">
            <img src="{HAKKIMDA['foto']}" alt="{ILETISIM['avukat_adi']} portresi" />
          </div>
        </div>
        <div class="about-card">
          <div class="signature">{ILETISIM['avukat_kisa']}</div>
          <div class="role">{HAKKIMDA['pozisyon']}</div>
          <div class="divider"></div>
          <div class="meta-row">{ICONS['edu']}<div><div class="k">Eğitim</div><div class="v">{HAKKIMDA['egitim']}</div></div></div>
          <div class="meta-row">{ICONS['pin']}<div><div class="k">Büro</div><div class="v">{ILETISIM['adres_tek']}</div></div></div>
          <div class="meta-row">{ICONS['phone']}<div><div class="k">İletişim</div><div class="v">{ILETISIM['telefon_goster']}</div></div></div>
          <div class="meta-row">{ICONS['mail']}<div><div class="k">E-Posta</div><div class="v">{ILETISIM['email']}</div></div></div>
        </div>
      </div>
      <div class="about-text reveal delay-1">
        <div class="section-eyebrow">Tanışalım</div>
        <h3>Hukukçunun görevi, müvekkilini yalnızca temsil etmek değil; ona <em style="font-style:italic;color:var(--gold)">doğru bir yol</em> göstermektir.</h3>
        {biyo_html}
        <div class="about-features">{ozellikler_html}</div>
      </div>
    </div>
  </div>
</section>"""
    
    # Prensipler
    prens_html = ""
    for i, p in enumerate(HAKKIMDA['prensipler']):
        delay = f" delay-{i}" if i else ""
        prens_html += f"""<div class="reveal{delay}" style="background:var(--paper);border:1px solid var(--line);border-radius:14px;padding:28px">
          <div style="font-family:var(--display);font-size:42px;color:var(--gold);font-weight:500;line-height:1;margin-bottom:14px">{p['numara']}</div>
          <h4 style="font-family:var(--display);font-size:22px;font-weight:600;margin-bottom:10px">{p['baslik']}</h4>
          <p style="font-size:14.5px;color:var(--muted);line-height:1.7">{p['aciklama']}</p>
        </div>"""
    
    approach = f"""<section class="section" style="background:var(--cream)">
  <div class="container">
    <div class="section-head reveal">
      <div class="section-eyebrow">Mesleki Yaklaşım</div>
      <h2 class="section-title">Çalışma <span class="italic">prensipleri</span></h2>
      <p class="section-desc">Hukuk pratiğinin sürdürülebilir tek temeli güvendir.</p>
    </div>
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px">{prens_html}</div>
  </div>
</section>"""
    
    html = head + build_topbar() + build_nav(depth, 'hakkimda') + page_hero + about + approach + cta_band(depth) + build_footer(depth)
    (OUT / 'hakkimda.html').write_text(html, encoding='utf-8')
    print(f"✓ hakkimda.html")


# ============ HİZMETLER GENEL ============
def build_hizmetler():
    depth = 0
    head = build_head(
        f"Hizmetler | {ILETISIM['avukat_adi']} | {ILETISIM['ofis_adi']}",
        f"{ILETISIM['ofis_adi']} hizmetleri: aile/boşanma, ceza, iş, icra-iflas, gayrimenkul-kira, ticaret-borçlar hukuku.",
        depth
    )
    
    page_hero = f"""<section class="page-hero">
  <div class="page-hero-bg" aria-hidden="true">Lex</div>
  <div class="container">
    <div class="breadcrumb">
      <a href="index.html">Anasayfa</a><span class="sep">/</span><span class="now">Hizmetler</span>
    </div>
    <h1>Sunduğumuz <span class="italic">hukuki hizmetler</span></h1>
    <p>{ILETISIM['ofis_adi']} olarak bireysel ve kurumsal müvekkillerimize hukukun farklı alanlarında bütüncül bir yaklaşımla danışmanlık ve dava takibi hizmeti sunuyoruz.</p>
  </div>
</section>"""
    
    cards_html = ""
    for i, h in enumerate(HIZMETLER):
        delay = f" delay-{(i%3)+1}" if (i%3) else ""
        lst_html = "".join(f"<li>{l}</li>" for l in h['alt_basliklar'])
        ikon = ICONS.get(h['ikon'], ICONS['scale'])
        cards_html += f"""<a class="service-card reveal{delay}" href="hizmetler/{h['slug']}.html">
          <span class="s-num">{h['sira']}</span>
          <div class="s-icon-wrap">{ikon}</div>
          <h3 class="s-title">{h['baslik']}</h3>
          <p class="s-desc">{h['kisa_aciklama']}</p>
          <ul class="s-list">{lst_html}</ul>
          <span class="s-link">Detaylı İncele {ICONS['arrow']}</span>
        </a>"""
    
    services = f"""<section class="section services"><div class="container"><div class="services-grid">{cards_html}</div></div></section>"""
    
    html = head + build_topbar() + build_nav(depth, 'hizmetler') + page_hero + services + cta_band(depth) + build_footer(depth)
    (OUT / 'hizmetler.html').write_text(html, encoding='utf-8')
    print(f"✓ hizmetler.html")


# ============ HİZMET DETAYLARI ============
def build_hizmet_detay(h):
    depth = 1
    head = build_head(
        h.get('seo_baslik', f"{h['baslik']} | {ILETISIM['avukat_adi']}"),
        h.get('seo_aciklama', h['kisa_aciklama']),
        depth
    )
    
    page_hero = f"""<section class="page-hero">
  <div class="page-hero-bg" aria-hidden="true">Lex</div>
  <div class="container">
    <div class="breadcrumb">
      <a href="../index.html">Anasayfa</a><span class="sep">/</span>
      <a href="../hizmetler.html">Hizmetler</a><span class="sep">/</span>
      <span class="now">{h['baslik']}</span>
    </div>
    <h1>{h['baslik']}</h1>
    <p>{h['giris']}</p>
  </div>
</section>"""
    
    sidebar_list_html = ""
    for hz in HIZMETLER:
        cls = ' class="curr"' if hz['slug'] == h['slug'] else ''
        sidebar_list_html += f'<a href="{hz["slug"]}.html"{cls}>{hz["baslik"]}</a>'
    
    main_content = render_icerik(h['icerik'])
    
    body = f"""<section class="service-detail">
  <div class="container">
    <div class="sd-grid">
      <div class="sd-main reveal">{main_content}</div>
      <aside class="sd-sidebar">
        <div class="sd-cta">
          <h4>Hukuki Destek Alın</h4>
          <p>{h['baslik']} alanında dosyanızla ilgili profesyonel destek için bizimle iletişime geçin.</p>
          <a href="https://wa.me/{ILETISIM['whatsapp']}" target="_blank" rel="noopener" class="cta-btn">{ICONS['whatsapp']} WhatsApp</a>
          <a href="tel:{ILETISIM['telefon_link']}" class="cta-btn ghost">{ICONS['phone']} Hemen Ara</a>
        </div>
        <div>
          <h4>Diğer Hizmetler</h4>
          <div class="sd-list">{sidebar_list_html}</div>
        </div>
        <div>
          <h4>Büro Bilgileri</h4>
          <p style="font-size:13.5px;color:var(--ink-soft);line-height:1.7">{ILETISIM['adres_1']}<br/>{ILETISIM['adres_2']}<br/>{ILETISIM['adres_3']}<br/>{ILETISIM['adres_4']}</p>
          <p style="font-size:13.5px;color:var(--gold);font-weight:600;margin-top:10px">{ILETISIM['telefon_goster']}</p>
        </div>
      </aside>
    </div>
  </div>
</section>"""
    
    html = head + build_topbar() + build_nav(depth, 'hizmetler') + page_hero + body + cta_band(depth) + build_footer(depth)
    (OUT / 'hizmetler' / f"{h['slug']}.html").write_text(html, encoding='utf-8')
    print(f"  ✓ hizmetler/{h['slug']}.html")


# ============ BLOG GENEL ============
def build_blog():
    depth = 0
    head = build_head(
        f"Blog | Hukuk Rehberleri | {ILETISIM['avukat_adi']}",
        f"{ILETISIM['ofis_adi']} blog yazıları: boşanma, ceza, iş, icra, kira ve miras hukuku alanlarında güncel rehberler.",
        depth
    )
    
    page_hero = f"""<section class="page-hero">
  <div class="page-hero-bg" aria-hidden="true">Blog</div>
  <div class="container">
    <div class="breadcrumb">
      <a href="index.html">Anasayfa</a><span class="sep">/</span><span class="now">Blog</span>
    </div>
    <h1>Güncel <span class="italic">hukuki</span> rehberler</h1>
    <p>Mevzuat değişiklikleri, sık karşılaşılan sorular ve dikkat edilmesi gereken hususlar için kısa ve sade bilgilendirme yazıları.</p>
  </div>
</section>"""
    
    patterns = [
        '<svg class="b-cover-pattern" viewBox="0 0 200 180" xmlns="http://www.w3.org/2000/svg" preserveAspectRatio="xMidYMid slice"><defs><pattern id="pa" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="rgba(184,152,90,0.25)"/></pattern></defs><rect width="200" height="180" fill="url(#pa)"/></svg>',
        '<svg class="b-cover-pattern" viewBox="0 0 200 180" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg"><g stroke="rgba(184,152,90,0.18)" fill="none" stroke-width="1"><line x1="0" y1="0" x2="200" y2="180"/><line x1="0" y1="36" x2="200" y2="216"/><line x1="0" y1="-36" x2="200" y2="144"/><line x1="0" y1="72" x2="200" y2="252"/></g></svg>',
        '<svg class="b-cover-pattern" viewBox="0 0 200 180" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg"><g fill="none" stroke="rgba(184,152,90,0.16)"><circle cx="100" cy="90" r="30"/><circle cx="100" cy="90" r="50"/><circle cx="100" cy="90" r="70"/><circle cx="100" cy="90" r="90"/></g></svg>',
    ]
    
    blog_html = ""
    for i, b in enumerate(BLOG):
        delay = f" delay-{i%3}" if (i%3) else ""
        ikon_svg = ICONS.get(b['ikon'], ICONS['doc']).replace('<svg ', '<svg class="icon" ')
        blog_html += f"""<a class="b-card reveal{delay}" href="blog/{b['slug']}.html">
          <div class="b-cover">
            <div class="b-cover-art"></div>
            {patterns[i%3]}
            <span class="b-cat">{b['kategori']}</span>
            {ikon_svg}
          </div>
          <div class="b-body">
            <div class="b-date">{b['tarih_goster']}</div>
            <h3 class="b-title">{b['baslik']}</h3>
            <p class="b-excerpt">{b['ozet']}</p>
            <span class="b-read">Yazıyı Oku</span>
          </div>
        </a>"""
    
    grid = f"""<section class="section blog"><div class="container"><div class="blog-grid">{blog_html}</div></div></section>"""
    
    html = head + build_topbar() + build_nav(depth, 'blog') + page_hero + grid + cta_band(depth) + build_footer(depth)
    (OUT / 'blog.html').write_text(html, encoding='utf-8')
    print(f"✓ blog.html")


# ============ BLOG DETAY ============
def build_blog_detay(b):
    depth = 1
    head = build_head(
        f"{b['baslik']} | {ILETISIM['avukat_adi']} Blog",
        b.get('seo_aciklama', b['ozet']),
        depth
    )
    
    page_hero = f"""<section class="page-hero">
  <div class="container">
    <div class="breadcrumb">
      <a href="../index.html">Anasayfa</a><span class="sep">/</span>
      <a href="../blog.html">Blog</a><span class="sep">/</span>
      <span class="now">{b['kategori']}</span>
    </div>
    <div style="display:inline-block; background:var(--gold); color:var(--ink); font-size:11px; letter-spacing:1.5px; text-transform:uppercase; font-weight:700; padding:5px 12px; border-radius:6px; margin-bottom:14px">{b['kategori']}</div>
    <h1>{b['baslik']}</h1>
    <p style="font-size: 14px; color: var(--muted); margin-top: 18px"><strong>{b['tarih_goster']}</strong> · {ILETISIM['avukat_adi']}</p>
  </div>
</section>"""
    
    main_content = render_icerik(b['icerik'])
    
    # İlgili yazılar (aynı kategoriden)
    related = [x for x in BLOG if x['kategori'] == b['kategori'] and x['slug'] != b['slug']][:3]
    rel_html = ""
    for r in related:
        rel_html += f'<a href="{r["slug"]}.html"><div class="dt">{r["baslik"]}</div></a>'
    if not rel_html:
        rel_html = '<p style="font-size:13px;color:var(--muted)">Yakında yeni yazılar.</p>'
    
    body = f"""<section class="service-detail">
  <div class="container">
    <div class="sd-grid">
      <div class="sd-main reveal">{main_content}
        <div style="margin-top:50px;padding-top:30px;border-top:1px solid var(--line)">
          <p style="font-size:13px;color:var(--muted);font-style:italic;line-height:1.7">Bu yazı genel bilgilendirme amacıyla hazırlanmıştır. Somut hukuki sorunlar için mutlaka bir avukata danışılması önerilir. İçerik, avukat–müvekkil ilişkisi oluşturmaz.</p>
        </div>
      </div>
      <aside class="sd-sidebar">
        <div class="sd-cta">
          <h4>Sorularınız mı var?</h4>
          <p>Yazıda ele alınan konularda dosyanız varsa bizimle iletişime geçin.</p>
          <a href="https://wa.me/{ILETISIM['whatsapp']}" target="_blank" rel="noopener" class="cta-btn">{ICONS['whatsapp']} WhatsApp</a>
          <a href="tel:{ILETISIM['telefon_link']}" class="cta-btn ghost">{ICONS['phone']} Hemen Ara</a>
        </div>
        <div>
          <h4>İlgili Yazılar</h4>
          <div class="sd-list">{rel_html}</div>
        </div>
      </aside>
    </div>
  </div>
</section>"""
    
    html = head + build_topbar() + build_nav(depth, 'blog') + page_hero + body + cta_band(depth) + build_footer(depth)
    (OUT / 'blog' / f"{b['slug']}.html").write_text(html, encoding='utf-8')
    print(f"  ✓ blog/{b['slug']}.html")


# ============ İLETİŞİM ============
def build_iletisim():
    depth = 0
    head = build_head(
        f"İletişim | {ILETISIM['avukat_adi']} | {ILETISIM['ofis_adi']}",
        f"{ILETISIM['ofis_adi']} iletişim: telefon, WhatsApp, e-posta ve Kayseri Kocasinan Boğaziçi Plaza adresi.",
        depth
    )
    
    page_hero = f"""<section class="page-hero">
  <div class="container">
    <div class="breadcrumb">
      <a href="index.html">Anasayfa</a><span class="sep">/</span><span class="now">İletişim</span>
    </div>
    <h1>Bizimle <span class="italic">iletişime</span> geçin</h1>
    <p>Dosyanızı kısa bir telefon görüşmesi ya da WhatsApp mesajıyla aktarabilir, en uygun yöntemle randevu alabilirsiniz. Görüşmeler tamamen mahrem tutulur.</p>
  </div>
</section>"""
    
    contact = f"""<section class="section contact" style="padding-top:clamp(50px,6vw,80px)">
  <div class="container">
    <div class="contact-grid">
      <div class="contact-info">
        <a class="c-card reveal" href="tel:{ILETISIM['telefon_link']}">
          <div class="ic">{ICONS['phone']}</div>
          <div class="info"><div class="lbl">Telefon</div><div class="val">{ILETISIM['telefon_goster']}</div><div class="sub">{ILETISIM['calisma_gunleri_detay']} arası</div></div>
        </a>
        <a class="c-card reveal delay-1" href="https://wa.me/{ILETISIM['whatsapp']}?text=Merhaba,%20hukuki%20bir%20konuda%20danışmak%20istiyorum." target="_blank" rel="noopener">
          <div class="ic">{ICONS['whatsapp']}</div>
          <div class="info"><div class="lbl">WhatsApp</div><div class="val">{ILETISIM['telefon_goster']}</div><div class="sub">Hızlı yazılı iletişim için tercih edilebilir</div></div>
        </a>
        <a class="c-card reveal delay-2" href="{ILETISIM['harita_url']}" target="_blank" rel="noopener">
          <div class="ic">{ICONS['pin']}</div>
          <div class="info"><div class="lbl">Büro Adresi</div><div class="val">{ILETISIM['adres_1']} {ILETISIM['adres_2']}</div><div class="sub">{ILETISIM['adres_3']} · {ILETISIM['adres_4']}</div></div>
        </a>
        <a class="c-card reveal delay-3" href="mailto:{ILETISIM['email']}">
          <div class="ic">{ICONS['mail']}</div>
          <div class="info"><div class="lbl">E-Posta</div><div class="val">{ILETISIM['email']}</div><div class="sub">Belge gönderimi için uygundur</div></div>
        </a>
        <div class="map-wrap reveal">
          <iframe src="{ILETISIM['harita_embed']}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Büro konumu"></iframe>
        </div>
      </div>
      <div class="contact-form-wrap reveal delay-1">
        <h3>Randevu Talep Formu</h3>
        <p class="sub">Aşağıdaki bilgileri doldurun, en kısa sürede size geri dönelim. Mesajınız tamamen gizli kalır.</p>
        <form id="contactForm" novalidate>
          <div class="form-row">
            <div class="form-field">
              <label for="adsoyad">Ad Soyad *</label>
              <input type="text" id="adsoyad" name="adsoyad" required placeholder="Adınız ve soyadınız" />
            </div>
            <div class="form-field">
              <label for="telefon">Telefon *</label>
              <input type="tel" id="telefon" name="telefon" required placeholder="05XX XXX XX XX" />
            </div>
          </div>
          <div class="form-row">
            <div class="form-field">
              <label for="email">E-Posta</label>
              <input type="email" id="email" name="email" placeholder="ornek@eposta.com" />
            </div>
            <div class="form-field">
              <label for="konu">Hukuk Alanı *</label>
              <select id="konu" name="konu" required>
                <option value="">Seçin...</option>
                {''.join(f'<option>{h["baslik"]}</option>' for h in HIZMETLER)}
                <option>Diğer</option>
              </select>
            </div>
          </div>
          <div class="form-field">
            <label for="mesaj">Mesajınız *</label>
            <textarea id="mesaj" name="mesaj" required placeholder="Konunuzu kısaca anlatın..."></textarea>
          </div>
          <button type="submit" class="submit-btn">Mesajı Gönder {ICONS['send']}</button>
          <div class="form-success" id="formSuccess">
            {ICONS['check']}
            <span>E-posta uygulamanız açılıyor; göndere basarak iletinizi tamamlayabilirsiniz.</span>
          </div>
          <p class="kvkk-note">* Bu form, Türkiye Barolar Birliği Reklam Yasağı Yönetmeliği'ne uygun olarak yalnızca iletişim amaçlıdır.</p>
        </form>
      </div>
    </div>
  </div>
</section>"""
    
    # SSS
    sss_items = ""
    for i, s in enumerate(SSS):
        op = ' open' if i == 0 else ''
        sss_items += f"""<div class="faq-item{op}">
          <button class="faq-q">{s['soru']} <span class="icon"></span></button>
          <div class="faq-a"><p>{s['cevap']}</p></div>
        </div>"""
    
    faq = f"""<section class="section faq">
  <div class="container">
    <div class="faq-wrap">
      <div class="reveal">
        <div class="section-eyebrow">Sıkça Sorulanlar</div>
        <h2 class="section-title">Merak edilenler, <span class="italic">sade cevaplarla.</span></h2>
      </div>
      <div class="faq-list reveal delay-1">{sss_items}</div>
    </div>
  </div>
</section>"""
    
    html = head + build_topbar() + build_nav(depth, 'iletisim') + page_hero + contact + faq + build_footer(depth)
    (OUT / 'iletisim.html').write_text(html, encoding='utf-8')
    print(f"✓ iletisim.html")


# ============ 404 ============
def build_404():
    depth = 0
    head = build_head(f"Sayfa Bulunamadı | {ILETISIM['avukat_adi']}", "Aradığınız sayfa bulunamadı.", depth)
    body = f"""<section class="section" style="min-height: 60vh; display: grid; place-items: center; text-align: center">
  <div class="container" style="max-width: 640px">
    <div style="font-family: var(--display); font-size: clamp(120px, 16vw, 200px); font-weight: 500; color: var(--gold); line-height: 1; font-style: italic; margin-bottom: 24px">404</div>
    <h1 style="font-family: var(--display); font-size: clamp(34px, 4vw, 52px); font-weight: 500; line-height: 1.1; margin-bottom: 18px">Bu sayfa <span style="font-style: italic; color: var(--ink-soft)">bulunamadı.</span></h1>
    <p style="color: var(--muted); font-size: 16.5px; line-height: 1.7; margin-bottom: 32px">Aradığınız sayfa taşınmış, silinmiş veya bağlantı yanlış girilmiş olabilir.</p>
    <div style="display: flex; gap: 12px; justify-content: center; flex-wrap: wrap">
      <a href="index.html" class="cta-btn">Anasayfaya Dön {ICONS['arrow']}</a>
      <a href="iletisim.html" class="cta-btn ghost">İletişim</a>
    </div>
  </div>
</section>"""
    html = head + build_topbar() + build_nav(depth) + body + build_footer(depth)
    (OUT / '404.html').write_text(html, encoding='utf-8')
    print(f"✓ 404.html")


# ============ SITEMAP.XML ============
def build_sitemap():
    urls = [
        ('', 1.0, 'monthly'),
        ('hakkimda.html', 0.8, 'monthly'),
        ('hizmetler.html', 0.9, 'monthly'),
        ('blog.html', 0.7, 'weekly'),
        ('iletisim.html', 0.8, 'yearly'),
    ]
    for h in HIZMETLER:
        urls.append((f"hizmetler/{h['slug']}.html", 0.9, 'monthly'))
    for b in BLOG:
        urls.append((f"blog/{b['slug']}.html", 0.6, 'monthly'))
    
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for url, prio, freq in urls:
        xml += f'  <url><loc>https://{ILETISIM["domain"]}/{url}</loc><changefreq>{freq}</changefreq><priority>{prio}</priority></url>\n'
    xml += '</urlset>\n'
    (OUT / 'sitemap.xml').write_text(xml, encoding='utf-8')
    print(f"✓ sitemap.xml")

def build_robots():
    txt = f"User-agent: *\nAllow: /\nDisallow: /admin/\nDisallow: /assets/script.js\n\nSitemap: https://{ILETISIM['domain']}/sitemap.xml\n"
    (OUT / 'robots.txt').write_text(txt, encoding='utf-8')
    print(f"✓ robots.txt")


# Hepsini çalıştır
build_hakkimda()
build_hizmetler()
for h in HIZMETLER:
    build_hizmet_detay(h)
build_blog()
for b in BLOG:
    build_blog_detay(b)
build_iletisim()
build_404()
build_sitemap()
build_robots()

print()
print("=" * 60)
print("✅ TÜM SİTE BAŞARIYLA OLUŞTURULDU")
print("=" * 60)
