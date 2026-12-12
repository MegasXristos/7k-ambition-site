document.addEventListener('DOMContentLoaded', function () {
  var canvas = document.getElementById('stars-canvas');
  if (canvas) {
    var ctx = canvas.getContext('2d');
    var stars = [];
    var resizeCanvas = function () { canvas.width = window.innerWidth; canvas.height = window.innerHeight; };
    var initStars = function () { stars = []; for (var i = 0; i < 160; i++) { stars.push({ x: Math.random()*canvas.width, y: Math.random()*canvas.height, r: Math.random()*1.2+0.2, o: Math.random()*0.6+0.1, speed: Math.random()*0.3+0.05 }); } };
    var drawStars = function () {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      stars.forEach(function (s) {
        ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, Math.PI*2);
        ctx.fillStyle = 'rgba(232,213,176,' + s.o + ')'; ctx.fill();
        s.o += s.speed * 0.02 * (Math.random() > 0.5 ? 1 : -1);
        s.o = Math.max(0.05, Math.min(0.8, s.o));
      });
      requestAnimationFrame(drawStars);
    };
    resizeCanvas(); initStars(); drawStars();
    window.addEventListener('resize', function () { resizeCanvas(); initStars(); });
  }

  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var obs = new IntersectionObserver(function (entries) {
      entries.forEach(function (e, i) {
        if (e.isIntersecting) { setTimeout(function () { e.target.classList.add('visible'); }, i * 80); obs.unobserve(e.target); }
      });
    }, { threshold: 0.08 });
    items.forEach(function (el) { obs.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('visible'); });
  }

  var hamburger = document.getElementById('navHamburger');
  var dropdown = document.getElementById('navDropdown');
  if (hamburger && dropdown) {
    hamburger.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = dropdown.classList.toggle('open');
      hamburger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('click', function () { dropdown.classList.remove('open'); hamburger.setAttribute('aria-expanded', 'false'); });
  }
});

(function () {
  var b = document.createElement('button');
  b.className = 'to-top';
  b.type = 'button';
  b.setAttribute('aria-label', 'Back to top');
  b.innerHTML = '&uarr;';
  document.body.appendChild(b);
  window.addEventListener('scroll', function () {
    b.classList.toggle('show', window.scrollY > 600);
  });
  b.addEventListener('click', function () {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
})();