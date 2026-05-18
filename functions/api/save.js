/**
 * Cloudflare Pages Function: /api/save
 * 
 * Admin panelinden gelen değişiklikleri GitHub'a commit eder.
 * GitHub API üzerinden çalışır.
 * 
 * Gerekli Environment Variables (Cloudflare Pages → Settings → Environment Variables):
 *   GITHUB_TOKEN     - GitHub Personal Access Token (repo scope)
 *   GITHUB_OWNER     - seyfettin38
 *   GITHUB_REPO      - avukatmehmetakiftamer
 *   ADMIN_PASSWORD   - Sadece doğrulama için ek güvenlik (opsiyonel)
 */

export async function onRequestPost(context) {
  const { request, env } = context;
  
  // CORS başlıkları
  const cors = {
    'Access-Control-Allow-Origin': '*',
    'Access-Control-Allow-Methods': 'POST, OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type',
  };
  
  try {
    // İstek gövdesini oku
    const body = await request.json();
    const { path, content, auth } = body;
    
    // Basit yetkilendirme kontrolü
    if (!auth || auth.length < 20) {
      return new Response(JSON.stringify({ error: 'Yetkisiz erişim' }), {
        status: 401,
        headers: { 'Content-Type': 'application/json', ...cors }
      });
    }
    
    if (!path || !content) {
      return new Response(JSON.stringify({ error: 'path ve content gerekli' }), {
        status: 400,
        headers: { 'Content-Type': 'application/json', ...cors }
      });
    }
    
    // Sadece data/ klasörüne yazmaya izin ver (güvenlik)
    if (!path.startsWith('data/') || path.includes('..')) {
      return new Response(JSON.stringify({ error: 'Geçersiz dosya yolu' }), {
        status: 403,
        headers: { 'Content-Type': 'application/json', ...cors }
      });
    }
    
    const GITHUB_TOKEN = env.GITHUB_TOKEN;
    const OWNER = env.GITHUB_OWNER || 'seyfettin38';
    const REPO = env.GITHUB_REPO || 'avukatmehmetakiftamer';
    
    if (!GITHUB_TOKEN) {
      return new Response(JSON.stringify({ 
        error: 'GitHub Token yapılandırılmamış. Cloudflare Pages > Settings > Environment Variables\'a GITHUB_TOKEN ekleyin.' 
      }), {
        status: 500,
        headers: { 'Content-Type': 'application/json', ...cors }
      });
    }
    
    const apiBase = `https://api.github.com/repos/${OWNER}/${REPO}/contents/${path}`;
    const headers = {
      'Authorization': `Bearer ${GITHUB_TOKEN}`,
      'Accept': 'application/vnd.github+json',
      'User-Agent': 'AS-Hukuk-Admin/1.0',
      'X-GitHub-Api-Version': '2022-11-28'
    };
    
    // Mevcut dosyayı al (SHA için)
    let currentSha = null;
    try {
      const getRes = await fetch(apiBase, { headers });
      if (getRes.ok) {
        const fileData = await getRes.json();
        currentSha = fileData.sha;
      }
    } catch (e) {
      // Dosya yoksa yeni oluştur
    }
    
    // İçeriği base64'e çevir (UTF-8 destekli)
    const jsonString = JSON.stringify(content, null, 2);
    const utf8Bytes = new TextEncoder().encode(jsonString);
    let binary = '';
    utf8Bytes.forEach(byte => binary += String.fromCharCode(byte));
    const base64Content = btoa(binary);
    
    // GitHub'a yaz (PUT)
    const commitBody = {
      message: `📝 Admin: ${path.split('/').pop()} güncellendi`,
      content: base64Content,
      branch: 'main'
    };
    if (currentSha) commitBody.sha = currentSha;
    
    const putRes = await fetch(apiBase, {
      method: 'PUT',
      headers: { ...headers, 'Content-Type': 'application/json' },
      body: JSON.stringify(commitBody)
    });
    
    if (!putRes.ok) {
      const errorText = await putRes.text();
      return new Response(JSON.stringify({ 
        error: `GitHub API hatası: ${putRes.status}`,
        detail: errorText.substring(0, 500)
      }), {
        status: 500,
        headers: { 'Content-Type': 'application/json', ...cors }
      });
    }
    
    const result = await putRes.json();
    
    return new Response(JSON.stringify({ 
      success: true, 
      message: 'Kaydedildi! Site 1-2 dakika içinde güncellenecek.',
      commit: result.commit?.sha?.substring(0, 7)
    }), {
      status: 200,
      headers: { 'Content-Type': 'application/json', ...cors }
    });
    
  } catch (e) {
    return new Response(JSON.stringify({ 
      error: 'Sunucu hatası: ' + e.message 
    }), {
      status: 500,
      headers: { 'Content-Type': 'application/json', ...cors }
    });
  }
}

// CORS preflight için
export async function onRequestOptions() {
  return new Response(null, {
    headers: {
      'Access-Control-Allow-Origin': '*',
      'Access-Control-Allow-Methods': 'POST, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type',
    }
  });
}
