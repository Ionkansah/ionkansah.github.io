// Small progressive enhancements. The page works fully without JavaScript.
(function () {
  document.documentElement.classList.add("js");

  var year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();

  var header = document.querySelector(".site-header");
  var onScroll = function () { header.classList.toggle("is-scrolled", window.scrollY > 8); };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // The one orchestrated moment: strike the old numbers when the band comes into view.
  var band = document.querySelector(".checks");
  if (!band) return;
  if (!("IntersectionObserver" in window)) { band.classList.add("is-shown"); return; }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) { band.classList.add("is-shown"); io.disconnect(); }
    });
  }, { threshold: 0.35 });
  io.observe(band);
})();
