window.addEventListener('load', () => {
  setTimeout(() => {
    const splash = document.getElementById('splash-screen');
    if (splash) {
      splash.classList.add('hidden');
    }
  }, 4000); // 4 seconds delay
});

function openModal() {
  document.getElementById('authModal').classList.add('open');
  document.body.style.overflow = 'hidden';
}

function changeLanguage(lang) {
  const langNames = {
    'en': 'English',
    'pa': 'ਪੰਜਾਬੀ',
    'fr': 'Français',
    'es': 'Español'
  };
  
  // Update dropdown button text
  document.getElementById('current-lang').innerHTML = `<i class="fas fa-globe"></i> ${langNames[lang]} <i class="fas fa-chevron-down"></i>`;
  
  // Here you would normally trigger a site-wide translation logic
  console.log(`Language changed to: ${lang}`);
  
  // Optional: show a small toast or alert
  // alert(`Language set to ${langNames[lang]}`);
}
function closeModal() {
  document.getElementById('authModal').classList.remove('open');
  document.body.style.overflow = '';
}
document.getElementById('authModal').addEventListener('click', function(e) {
  if (e.target === this) closeModal();
});

function switchModalTab(btn, tab) {
  document.querySelectorAll('.modal-tab').forEach(t => t.classList.remove('active'));
  btn.classList.add('active');
  document.getElementById('modal-login').style.display = tab === 'login' ? 'block' : 'none';
  document.getElementById('modal-register').style.display = tab === 'register' ? 'block' : 'none';
}

function switchTab(btn, tab) {
  document.querySelectorAll('.tab-btn').forEach(t => t.classList.remove('active'));
  btn.classList.add('active');
}

// Animate cards on scroll
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.style.opacity = '1';
      entry.target.style.transform = 'translateY(0)';
    }
  });
}, { threshold: 0.1 });

document.querySelectorAll('.cat-card, .testi-card, .step-card, .employer-card').forEach(el => {
  el.style.opacity = '0';
  el.style.transform = 'translateY(20px)';
  el.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
  observer.observe(el);
});
