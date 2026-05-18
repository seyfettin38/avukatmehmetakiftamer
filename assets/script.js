// ============ NAV SCROLL ============
const nav = document.getElementById('nav');
if (nav) {
  window.addEventListener('scroll', () => {
    if (window.scrollY > 30) nav.classList.add('scrolled');
    else nav.classList.remove('scrolled');
  }, { passive: true });
}

// ============ MOBİL MENÜ ============
const menuToggle = document.getElementById('menuToggle');
const menu = document.getElementById('menu');
const overlay = document.getElementById('menuOverlay');

function closeMenu() {
  if (!menuToggle) return;
  menuToggle.classList.remove('open');
  menu.classList.remove('open');
  if (overlay) overlay.classList.remove('open');
  document.body.style.overflow = '';
  // Close all dropdowns
  document.querySelectorAll('.dropdown.open').forEach(d => d.classList.remove('open'));
}

if (menuToggle) {
  menuToggle.addEventListener('click', () => {
    const isOpen = menu.classList.toggle('open');
    menuToggle.classList.toggle('open', isOpen);
    if (overlay) overlay.classList.toggle('open', isOpen);
    document.body.style.overflow = isOpen ? 'hidden' : '';
  });
}
if (overlay) overlay.addEventListener('click', closeMenu);

// Mobil dropdown — tıklamayla aç
document.querySelectorAll('.dropdown > a').forEach(link => {
  link.addEventListener('click', (e) => {
    // Yalnızca mobile'da
    if (window.innerWidth <= 1080) {
      e.preventDefault();
      const dd = link.parentElement;
      dd.classList.toggle('open');
    }
  });
});

// Menüde link tıklanınca mobile'da kapat (ama dropdown başlığı hariç)
if (menu) {
  menu.querySelectorAll('a').forEach(a => {
    if (a.parentElement.classList.contains('dropdown')) return;
    a.addEventListener('click', () => {
      if (window.innerWidth <= 1080) closeMenu();
    });
  });
}

// ============ REVEAL ANIMASYONU ============
const reveals = document.querySelectorAll('.reveal');
if ('IntersectionObserver' in window) {
  const ro = new IntersectionObserver((entries) => {
    entries.forEach(en => {
      if (en.isIntersecting) {
        en.target.classList.add('in');
        ro.unobserve(en.target);
      }
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -50px 0px' });
  reveals.forEach(r => ro.observe(r));
} else {
  reveals.forEach(r => r.classList.add('in'));
}

// ============ FAQ ACCORDION ============
document.querySelectorAll('.faq-q').forEach(btn => {
  btn.addEventListener('click', () => {
    const item = btn.parentElement;
    const wasOpen = item.classList.contains('open');
    item.parentElement.querySelectorAll('.faq-item').forEach(i => i.classList.remove('open'));
    if (!wasOpen) item.classList.add('open');
  });
});

// ============ FORM ============
const form = document.getElementById('contactForm');
const success = document.getElementById('formSuccess');
if (form) {
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const ad = form.adsoyad.value.trim();
    const tel = form.telefon.value.trim();
    const email = form.email ? form.email.value.trim() : '';
    const konu = form.konu.value;
    const mesaj = form.mesaj.value.trim();
    if (!ad || !tel || !konu || !mesaj) {
      alert('Lütfen yıldızlı alanları doldurun.');
      return;
    }
    const subject = encodeURIComponent('[Web Formu] ' + konu + ' — ' + ad);
    const body = encodeURIComponent(
      'Ad Soyad: ' + ad + '\n' +
      'Telefon: ' + tel + '\n' +
      'E-Posta: ' + (email || '-') + '\n' +
      'Konu: ' + konu + '\n\n' +
      'Mesaj:\n' + mesaj + '\n'
    );
    window.location.href = 'mailto:av.mehmetakiftamer@gmail.com?subject=' + subject + '&body=' + body;
    if (success) {
      success.classList.add('show');
      setTimeout(() => success.classList.remove('show'), 8000);
    }
  });
}

// ============ AKTİF NAVIGATION (basit yol kontrolü) ============
(function() {
  const path = window.location.pathname.replace(/\/$/, '').toLowerCase();
  const file = path.split('/').pop() || 'index.html';
  document.querySelectorAll('.menu a[href]').forEach(a => {
    const href = a.getAttribute('href').replace(/\/$/, '').toLowerCase();
    const hrefFile = href.split('/').pop();
    if (href === '' || href === '#') return;
    if (hrefFile === file ||
        (file === '' && (hrefFile === 'index.html' || hrefFile === '/' )) ||
        (file === 'index.html' && href === '/')) {
      a.classList.add('active');
      const parent = a.closest('.dropdown');
      if (parent) parent.classList.add('active');
    }
  });
})();
