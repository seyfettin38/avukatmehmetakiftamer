/**
 * POST /api/delete
 * GitHub'dan dosya siler (admin paneli için)
 */
export async function onRequestPost(context) {
  const { request, env } = context;
  const cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'POST,OPTIONS', 'Access-Control-Allow-Headers': 'Content-Type' };
  
  try {
    const body = await request.json();
    const { path, auth } = body;
    
    if (!auth || auth.length < 20) {
      return new Response(JSON.stringify({ error: 'Yetkisiz' }), { status: 401, headers: { 'Content-Type': 'application/json', ...cors } });
    }
    if (!path || !path.startsWith('data/') || path.includes('..')) {
      return new Response(JSON.stringify({ error: 'Geçersiz yol' }), { status: 403, headers: { 'Content-Type': 'application/json', ...cors } });
    }
    
    const GITHUB_TOKEN = env.GITHUB_TOKEN;
    const OWNER = env.GITHUB_OWNER || 'seyfettin38';
    const REPO = env.GITHUB_REPO || 'avukatmehmetakiftamer';
    
    if (!GITHUB_TOKEN) {
      return new Response(JSON.stringify({ error: 'GitHub Token yapılandırılmamış' }), { status: 500, headers: { 'Content-Type': 'application/json', ...cors } });
    }
    
    const apiBase = `https://api.github.com/repos/${OWNER}/${REPO}/contents/${path}`;
    const headers = {
      'Authorization': `Bearer ${GITHUB_TOKEN}`,
      'Accept': 'application/vnd.github+json',
      'User-Agent': 'AS-Hukuk-Admin/1.0'
    };
    
    // SHA'yı al
    const getRes = await fetch(apiBase, { headers });
    if (!getRes.ok) {
      return new Response(JSON.stringify({ error: 'Dosya bulunamadı' }), { status: 404, headers: { 'Content-Type': 'application/json', ...cors } });
    }
    const fileData = await getRes.json();
    
    // Sil
    const delRes = await fetch(apiBase, {
      method: 'DELETE',
      headers: { ...headers, 'Content-Type': 'application/json' },
      body: JSON.stringify({
        message: `🗑️ Admin: ${path.split('/').pop()} silindi`,
        sha: fileData.sha,
        branch: 'main'
      })
    });
    
    if (!delRes.ok) {
      const errorText = await delRes.text();
      return new Response(JSON.stringify({ error: `GitHub: ${delRes.status}`, detail: errorText.substring(0, 300) }), { status: 500, headers: { 'Content-Type': 'application/json', ...cors } });
    }
    
    return new Response(JSON.stringify({ success: true }), { status: 200, headers: { 'Content-Type': 'application/json', ...cors } });
  } catch (e) {
    return new Response(JSON.stringify({ error: e.message }), { status: 500, headers: { 'Content-Type': 'application/json', ...cors } });
  }
}

export async function onRequestOptions() {
  return new Response(null, { headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'POST,OPTIONS', 'Access-Control-Allow-Headers': 'Content-Type' } });
}
