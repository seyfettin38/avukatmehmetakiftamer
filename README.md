# 🏛️ Av. Mehmet Akif Tamer | AS Hukuk Ofisi — Web Sitesi & Yönetim Paneli

Bu dosyayı **dikkatle okuyun**. Tüm kurulum ve kullanım buradadır.

---

## 📦 NEDİR BU?

Tam profesyonel avukatlık web sitesi + Mehmet Akif Bey'in kullanabileceği **admin paneli**.

```
🌐 Web Sitesi:      avukatmehmetakiftamer.com.tr
👨‍💼 Admin Paneli:   avukatmehmetakiftamer.com.tr/admin
🐙 Kaynak Kodu:    github.com/seyfettin38/avukatmehmetakiftamer
☁️ Hosting:        Cloudflare Pages (ücretsiz)
```

**Nasıl çalışıyor?**

1. Mehmet Akif Bey `/admin`'e girer → GitHub şifresiyle giriş yapar
2. İçerik düzenler, kaydeder
3. GitHub'a otomatik kaydolur
4. GitHub Actions çalışır → siteyi yeniden build eder
5. Cloudflare 1 dakika içinde yeni hâli yayına alır

**Mehmet Akif Bey hiçbir kod görmez!**

---

## 🚀 KURULUM REHBERİ (TEK SEFERLİK — 25 DK)

### ADIM 1: GitHub'da Repository Oluştur (2 dk)

**Daha önce yapmadıysan:**

1. github.com/new aç
2. **Repository name**: `avukatmehmetakiftamer`
3. **Public** seç (ücretsiz)
4. **Add a README file** ✅ İŞARETLE
5. **Create repository** bas

GitHub seni repo'ya yönlendirir.

---

### ADIM 2: Dosyaları GitHub'a Yükle (3 dk)

**En kolay yol: web arayüzünden**

1. Yeni oluşturduğun repo'da **"Add file"** → **"Upload files"** tıkla
2. ZIP'i bilgisayarında **çıkartmış** olduğun `akiftamer_full` klasörünün **İÇİNDEKİ TÜM DOSYALARI** sürükle (klasörü değil, içeriği!)
3. Dosyalar yüklenirken biraz beklersin
4. En altta **"Commit changes"** bas

✅ Repo'da artık tüm dosyalar var.

---

### ADIM 3: admin/config.yml Dosyasını Düzelt (1 dk)

⚠️ **ÇOK ÖNEMLİ — Bunu atlama!**

1. Repo'da **admin/config.yml** dosyasına tıkla
2. Sağ üstte **kalem ikonu (✏️ Edit)** bas
3. En üstte şunu göreceksin:
   ```yaml
   backend:
     name: github
     repo: KULLANICI_ADIN/avukatmehmetakiftamer
   ```
4. `KULLANICI_ADIN` yazan yeri **kendi GitHub kullanıcı adınla değiştir**:
   ```yaml
   backend:
     name: github
     repo: seyfettin38/avukatmehmetakiftamer
   ```
5. Sağ üstte **"Commit changes"** bas → **"Commit changes"** bas

---

### ADIM 4: GitHub OAuth Uygulaması Oluştur (5 dk)

Mehmet Akif Bey'in admin'e giriş yapabilmesi için bir OAuth uygulaması gerek.

1. github.com'da sağ üstte profil resmi → **"Settings"**
2. Sol menüden en alta in → **"Developer settings"**
3. **"OAuth Apps"** → **"New OAuth App"**
4. Form doldur:
   - **Application name**: `AS Hukuk Ofisi Admin`
   - **Homepage URL**: `https://avukatmehmetakiftamer.com.tr`
   - **Authorization callback URL**: `https://api.netlify.com/auth/done`
5. **"Register application"** bas
6. **Client ID**'yi kopyala (sayfada görünür)
7. **"Generate a new client secret"** → çıkan secret'i de kopyala
8. **İkisini de bir yere kaydet** — birazdan lazım olacak

---

### ADIM 5: Netlify'da Auth Sunucusu Kur (5 dk)

⚠️ Netlify'a hosting **değil**, sadece **giriş sistemi** için kayıt olacağız. Ücretsiz.

1. netlify.com'da hesap aç (GitHub ile gir)
2. Üst menüden **"Sites"** → **"Add new site"** → **"Import an existing project"**
3. **GitHub'ı seç** → izin ver
4. Repo listesinden **`avukatmehmetakiftamer`** repo'yu seç
5. Karşına gelen ekranda **Build settings**:
   - Build command: BOŞ BIRAK
   - Publish directory: `.` (nokta)
6. **"Deploy site"** bas → bekle (~1 dk)

Site Netlify'a kurulunca (kullanmayacağız ama gerekli):

7. Üstte **Site name** sekmesi → **"Site configuration"** → **"Identity"** sekmesi
8. **"Enable Identity"** bas
9. Aynı sayfada **"Registration preferences"** → **"Invite only"** seç (sadece davetliler giriş yapabilsin)
10. Sayfada aşağı in → **"External providers"** → **"Add provider"** → **"GitHub"** seç
11. Adım 4'te kopyaladığın **Client ID** ve **Client Secret**'i yapıştır
12. **"Save"** bas

---

### ADIM 6: Mehmet Akif Bey'i Davet Et (1 dk)

1. Netlify'da **"Identity"** sekmesi → **"Invite users"** bas
2. Mehmet Akif Bey'in e-postasını gir: `av.mehmetakiftamer@gmail.com`
3. **"Send"** bas

Mehmet Akif Bey e-postasına bir davet gelir, link tıklar, şifre belirler. Artık `/admin`'e girebilir.

---

### ADIM 7: Cloudflare Pages'i GitHub'a Bağla (3 dk)

Şu an Cloudflare manuel yükleme moduna ayarlı. GitHub'a bağlayacağız ki **her değişiklik otomatik yayına alınsın**.

1. Cloudflare'de eski projeyi **SİL** (panik yapma, GitHub'da var):
   - Workers & Pages → `avukatmehmetakiftamer` → **Settings** → en altta **"Delete project"**
2. Workers & Pages ana sayfaya dön → **"Create application"** → **"Pages"** sekmesi
3. **"Connect to Git"** seç
4. GitHub'ı seç → izin ver
5. Repository: **`avukatmehmetakiftamer`** seç → **Begin setup**
6. **Project name**: `avukatmehmetakiftamer`
7. **Production branch**: `main`
8. **Build settings**:
   - Framework preset: **None**
   - Build command: **BOŞ BIRAK**
   - Build output directory: **`/`**
9. **"Save and Deploy"** bas
10. 1-2 dakika bekle → ✅ canlı

---

### ADIM 8: Custom Domain Ekle (3 dk)

1. Cloudflare Pages projesinde → **"Custom domains"** sekmesi
2. **"Set up a custom domain"** bas
3. `avukatmehmetakiftamer.com.tr` yaz → **Continue**
4. Cloudflare DNS ayarı isterse:
   - Natro paneline gir → **DNS Yönetimi**
   - 2 CNAME kaydı ekle:
     ```
     Type: CNAME, Name: @,   Value: avukatmehmetakiftamer.pages.dev
     Type: CNAME, Name: www, Value: avukatmehmetakiftamer.pages.dev
     ```
5. **Activate** bas → SSL otomatik kurulur (5-30 dk)

---

## ✅ KURULUM TAMAM!

Şimdi:
- `avukatmehmetakiftamer.com.tr` → siten yayında
- `avukatmehmetakiftamer.com.tr/admin` → Mehmet Akif Bey giriş yapar, içerikleri düzenler

---

## 👨‍💼 MEHMET AKİF BEY İÇİN KULLANIM

### Admin Paneline Giriş
1. Tarayıcıdan `avukatmehmetakiftamer.com.tr/admin` aç
2. Netlify'dan gelen davet e-postasıyla belirlediği şifreyle giriş yap
3. Veya "Login with GitHub" ile gir

### Neler Yapılabilir?

**⚙️ Genel Ayarlar:**
- 📞 Telefon, e-posta, adres, çalışma saatleri
- 👤 Hakkımda bilgileri, biyografi, fotoğraf
- 🏠 Anasayfa başlığı, açıklaması, istatistikler

**⚖️ Hizmetler:** Mevcut 6 hizmet düzenlenebilir veya **yeni hizmet eklenebilir**

**📝 Blog:** Mevcut 6 yazı düzenlenebilir veya **yeni yazı eklenebilir**

**💬 Müvekkil Yorumları:** Yorum ekle/düzenle/sil

**❓ SSS:** Soru-cevap ekle/düzenle/sil

**🔄 Çalışma Süreci:** 4 adımı düzenle

### Değişiklik Yapma Adımları
1. Düzenlemek istediğin bölüme tıkla
2. Değişiklikleri yap
3. Sağ üstte **"Publish"** bas
4. **~1 dakika** sonra site yayında!

---

## 🛠️ TEKNİK BİLGİLER

### Klasör Yapısı
```
akiftamer_full/
├── index.html, hakkimda.html, ...    # Otomatik üretilen sayfalar
├── admin/                            # Admin paneli (Decap CMS)
├── data/                             # İçerik (JSON dosyaları)
│   ├── ayarlar/                      # Genel ayarlar
│   ├── hizmetler/                    # Hizmet sayfaları
│   ├── blog/                         # Blog yazıları
│   ├── yorumlar.json
│   ├── sss.json
│   └── surec.json
├── assets/                           # CSS, JS, görseller
│   └── uploads/                      # Admin'den yüklenen görseller
├── scripts/build.py                  # Site builder
└── .github/workflows/build.yml       # Otomatik build
```

### Site Nasıl Çalışıyor?
1. İçerik `data/*.json` dosyalarında
2. `scripts/build.py` JSON'ları okur → HTML üretir
3. Admin'de değişiklik → GitHub commit
4. GitHub Actions → `build.py` çalıştırır → HTML'leri günceller
5. Cloudflare Pages → yeni HTML'leri yayına alır

### Manuel Build (Geliştirme için)
```bash
python3 scripts/build.py
```

---

## 📞 SORUNLAR VE ÇÖZÜMLER

### Admin paneline giremiyorum
- Netlify'da Identity etkin mi kontrol et
- Mehmet Akif Bey davet edildi mi?
- GitHub OAuth ayarı doğru mu (Adım 4-5)

### Değişiklik yaptım, site güncellenmedi
- GitHub'da **Actions** sekmesine bak → build başarılı mı?
- Cloudflare Pages'de **Deployments**'a bak → yeni deployment var mı?
- 1-2 dakika bekle, hard refresh (Ctrl+Shift+R) yap

### Görsel yüklenmesi başarısız
- Dosya boyutu 5MB'ı geçmemeli
- Sadece `.jpg, .png, .webp, .svg` desteklenir

---

## 🎯 BAĞLANTILAR

- **Site:** https://avukatmehmetakiftamer.com.tr
- **Admin:** https://avukatmehmetakiftamer.com.tr/admin
- **GitHub:** https://github.com/seyfettin38/avukatmehmetakiftamer
- **Cloudflare:** https://dash.cloudflare.com
- **Netlify (Identity):** https://app.netlify.com

---

## 💡 İPUÇLARI

- **Otomatik yedek:** Tüm içerik GitHub'da, asla kaybolmaz
- **Geri alma:** Yanlış değişiklik mi yaptın? GitHub'da geçmişe dönüp eski hâli geri alabilirsin
- **Hız:** Site Cloudflare'in dünyaca yaygın ağında, **saniyenin altında** açılır
- **SEO:** Sitemap.xml otomatik üretilir; Google Search Console'a `avukatmehmetakiftamer.com.tr/sitemap.xml` ekle

---

**Tasarım & Geliştirme:** Seyfettin Gök
**Yıl:** 2026

Sorun çıkarsa: ZIP'i indir, baştan başla; veri kayıp olmaz çünkü GitHub'da.
