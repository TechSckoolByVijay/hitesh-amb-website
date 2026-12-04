/* Amit Misthan Bhandar — site behaviour (no dependencies) */
(function () {
  "use strict";
  var C = window.AMB || {};
  var WA = C.whatsapp || "916375635619";

  function waLink(text) {
    return "https://wa.me/" + WA + "?text=" + encodeURIComponent(text);
  }

  // Mobile navigation
  var toggle = document.querySelector(".nav-toggle");
  if (toggle) {
    toggle.addEventListener("click", function () {
      var open = document.body.classList.toggle("nav-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.querySelectorAll(".nav a").forEach(function (a) {
      a.addEventListener("click", function () {
        document.body.classList.remove("nav-open");
        toggle.setAttribute("aria-expanded", "false");
      });
    });
  }

  // WhatsApp links: <a data-wa="message"> or <a data-wa-product="Kaju Katli">
  document.querySelectorAll("[data-wa], [data-wa-product]").forEach(function (a) {
    var product = a.getAttribute("data-wa-product");
    var msg = product
      ? "राम राम जी! मुझे *" + product + "* ऑर्डर करना है। कृपया आज का भाव बताइए।"
      : a.getAttribute("data-wa") || "राम राम जी! मुझे मिठाई ऑर्डर करनी है।";
    a.href = waLink(msg);
    a.target = "_blank";
    a.rel = "noopener";
  });

  // Phone links
  document.querySelectorAll("[data-call]").forEach(function (a) {
    var n = a.getAttribute("data-call") === "2" ? C.phone2 : C.phone1;
    if (n) a.href = "tel:" + n;
  });

  // Google Form links (hidden until a URL is configured)
  document.querySelectorAll("[data-gform]").forEach(function (el) {
    if (C.googleFormUrl) {
      var a = el.tagName === "A" ? el : el.querySelector("a");
      if (a) { a.href = C.googleFormUrl; a.target = "_blank"; a.rel = "noopener"; }
      el.hidden = false;
    } else {
      el.hidden = true;
    }
  });

  // Forms that compose a WhatsApp message
  document.querySelectorAll("form[data-wa-form]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var title = form.getAttribute("data-wa-form");
      var lines = ["राम राम जी! *" + title + "*", ""];
      var seen = {};
      Array.prototype.forEach.call(form.elements, function (el) {
        if (!el.name || seen[el.name]) return;
        var label = el.getAttribute("data-label") || el.name;
        var val;
        if (el.type === "checkbox") {
          seen[el.name] = true;
          val = Array.prototype.filter.call(form.querySelectorAll('[name="' + el.name + '"]:checked'), function (c) { return true; })
            .map(function (c) { return c.value; }).join(", ");
          label = form.querySelector('[name="' + el.name + '"]').getAttribute("data-label") || label;
        } else {
          val = (el.value || "").trim();
        }
        if (val) lines.push("• " + label + ": " + val);
      });
      window.open(waLink(lines.join("\n")), "_blank", "noopener");
    });
  });

  // Owner photo: fall back to placeholder until images/owner/owner.jpg exists
  document.querySelectorAll("img[data-fallback]").forEach(function (img) {
    function fb() { img.onerror = null; img.src = img.getAttribute("data-fallback"); }
    if (img.complete && img.naturalWidth === 0) fb(); else img.onerror = fb;
  });

  // Gallery lightbox
  var box = document.querySelector("dialog.lightbox");
  if (box && box.showModal) {
    var bimg = box.querySelector("img");
    document.querySelectorAll("a[data-lightbox]").forEach(function (a) {
      a.addEventListener("click", function (e) {
        e.preventDefault();
        bimg.src = a.getAttribute("href");
        bimg.alt = (a.querySelector("img") || {}).alt || "";
        box.showModal();
      });
    });
    box.addEventListener("click", function () { box.close(); });
  }

  // Footer year
  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
