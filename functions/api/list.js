/**
 * GET /api/list?folder=data/hizmetler
 * Klasör içeriğini listeler (admin paneli için)
 */
export async function onRequestGet(context) {
  const { request, env } = context;
  const url = new URL(request.url);
  const folder = url.searchParams.get('folder');
  const auth = url.searchParams.get('auth');
  
  const cors = { 'Access-Control-Allow-Origin': '*' };
  
  if (!auth || auth.length < 20) {
    return new Response(JSON.stringify({ error: 'Yetkisiz' }), { status: 401, headers: { 'Content-Type': 'application/json', ...cors } });
  }
  if (!folder || folder.includes('..')) {
    return new Response(JSON.stringify({ error: 'Geçersiz klasör' }), { status: 400, headers: { 'Content-Type': 'application/json', ...cors } });
  }
  
  const GITHUB_TOKEN = env.GITHUB_TOKEN;
  const OWNER = env.GITHUB_OWNER || 'seyfettin38';
  const REPO = env.GITHUB_REPO || 'avukatmehmetakiftamer';
  
  if (!GITHUB_TOKEN) {
    return new Response(JSON.stringify({ error: 'GitHub Token yapılandırılmamış' }), { status: 500, headers: { 'Content-Type': 'application/json', ...cors } });
  }
  
  try {
    const res = await fetch(`https://api.github.com/repos/${OWNER}/${REPO}/contents/${folder}`, {
      headers: {
        'Authorization': `Bearer ${GITHUB_TOKEN}`,
        'Accept': 'application/vnd.github+json',
        'User-Agent': 'AS-Hukuk-Admin/1.0'
      }
    });
    
    if (!res.ok) {
      return new Response(JSON.stringify({ files: [] }), { status: 200, headers: { 'Content-Type': 'application/json', ...cors } });
    }
    
    const data = await res.json();
    const files = (Array.isArray(data) ? data : []).filter(f => f.type === 'file' && f.name.endsWith('.json')).map(f => ({
      name: f.name,
      path: f.path,
      sha: f.sha
    }));
    
    return new Response(JSON.stringify({ files }), { status: 200, headers: { 'Content-Type': 'application/json', ...cors } });
  } catch (e) {
    return new Response(JSON.stringify({ error: e.message }), { status: 500, headers: { 'Content-Type': 'application/json', ...cors } });
  }
}
