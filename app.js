/* Grinchmas Craft Studio */
(function () {
  "use strict";

  const $ = (sel, el) => (el || document).querySelector(sel);
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const src = (it) => `assets/${it.dir}/${it.file}`;

  /* ---------- snow ---------- */
  const snow = $("#snow");
  for (let i = 0; i < 42; i++) {
    const f = document.createElement("i");
    const size = 2 + Math.random() * 4;
    f.style.left = Math.random() * 100 + "vw";
    f.style.width = f.style.height = size + "px";
    f.style.opacity = 0.25 + Math.random() * 0.5;
    f.style.animationDuration = 9 + Math.random() * 16 + "s";
    f.style.animationDelay = -Math.random() * 24 + "s";
    snow.appendChild(f);
  }

  /* ---------- stat chips ---------- */
  const nOrig = ITEMS.filter((i) => i.origin === "original").length;
  const nNew = ITEMS.length - nOrig;
  const cats = new Set(ITEMS.map((i) => i.cat)).size;
  $("#statChips").innerHTML = `
    <span class="chip"><strong>${ITEMS.length}</strong> sheets</span>
    <span class="chip"><strong>${cats}</strong> categories</span>
    <span class="chip"><strong>${nOrig}</strong> originals + <strong>${nNew}</strong> new</span>
    <span class="chip">A4 <strong>ready</strong></span>`;

  /* ---------- sections & cards ---------- */
  const sectionsEl = $("#sections");
  let flat = []; // items in display order (for lightbox + print)

  SECTIONS.forEach((sec) => {
    const items = ITEMS.filter((i) => i.cat === sec.cat);
    if (!items.length) return;
    items.forEach((it) => flat.push(it));

    const el = document.createElement("section");
    el.className = "section";
    el.id = "sec-" + sec.id;
    el.innerHTML = `
      <div class="section-head">
        <div>
          <span class="section-id">${sec.num} · ${esc(sec.kicker)}</span>
          <h2>${sec.title}</h2>
          <p class="section-sub">${sec.desc}</p>
        </div>
        <div class="section-meta"><b>${items.length}</b> SHEET${items.length === 1 ? "" : "S"}</div>
      </div>
      <div class="grid"></div>`;

    const grid = $(".grid", el);
    items.forEach((it) => {
      const idx = flat.length - 1;
      const card = document.createElement("article");
      card.className = "card";
      card.innerHTML = `
        <figure class="thumb" tabindex="0" role="button" aria-label="Preview ${it.file}">
          <img src="${src(it)}" alt="${esc(it.title)}" loading="lazy">
        </figure>
        <div class="card-body">
          <div class="card-top">
            <span class="badge cat-${it.cat}">${it.cat}</span>
            <span class="badge origin${it.origin === "new" ? " origin-new" : ""}">${it.origin === "new" ? "NEW" : "ORIGINAL"}</span>
            ${it.lang ? `<span class="badge lang">${it.lang}</span>` : ""}
          </div>
          <h3>${it.title}</h3>
          <p>${it.desc}</p>
          <div class="card-actions">
            <button class="btn primary" data-view="${idx}" type="button">View</button>
            <a class="btn outline" href="${src(it)}" download>Download</a>
            <button class="btn outline" data-print="${idx}" type="button">Print</button>
          </div>
        </div>`;
      $(".thumb", card).addEventListener("click", () => openLightbox(idx));
      $(".thumb", card).addEventListener("keydown", (e) => {
        if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openLightbox(idx); }
      });
      $("[data-view]", card).addEventListener("click", () => openLightbox(idx));
      $("[data-print]", card).addEventListener("click", () => printSingle(idx));
      // orientation badge once the image knows its size
      const img = $("img", card);
      img.addEventListener("load", () => {
        const o = img.naturalWidth >= img.naturalHeight ? "landscape" : "portrait";
        const top = $(".card-top", card);
        const b = document.createElement("span");
        b.className = "badge lang";
        b.textContent = o;
        top.appendChild(b);
      }, { once: true });
      grid.appendChild(card);
    });
    sectionsEl.appendChild(el);
  });

  /* ---------- print root (one sheet per page) ---------- */
  const printRoot = $("#printRoot");
  flat.forEach((it, idx) => {
    const page = document.createElement("div");
    page.className = "print-page";
    page.dataset.idx = idx;
    page.innerHTML = `
      <p class="pp-kicker">GRINCHMAS CRAFT STUDIO · SHEET ${String(idx + 1).padStart(2, "0")} / ${flat.length}</p>
      <h2>${it.title}</h2>
      <img src="${src(it)}" alt="">`;
    printRoot.appendChild(page);
  });

  $("#printPackBtn").addEventListener("click", () => {
    printRoot.classList.remove("is-single");
    window.print();
  });

  function printSingle(idx) {
    printRoot.classList.add("is-single");
    printRoot.querySelectorAll(".print-page").forEach((p) => p.classList.toggle("current", +p.dataset.idx === idx));
    window.print();
  }

  /* ---------- lightbox ---------- */
  const lb = $("#lightbox");
  const lbImg = $("#lbImg");
  let current = -1;

  function renderLb() {
    const it = flat[current];
    lbImg.src = src(it);
    lbImg.alt = it.title;
    $("#lbTitle").innerHTML = it.title;
    $("#lbBadges").innerHTML = `
      <span class="badge cat-${it.cat}">${it.cat}</span>
      <span class="badge origin${it.origin === "new" ? " origin-new" : ""}">${it.origin === "new" ? "NEW" : "ORIGINAL"}</span>
      ${it.lang ? `<span class="badge lang">${it.lang}</span>` : ""}
      <span class="badge lang">${String(current + 1).padStart(2, "0")} / ${flat.length}</span>`;
    $("#lbDownload").href = src(it);
    $("#lbDownload").setAttribute("download", it.file);
    $("#lbCount").textContent = `SHEET ${String(current + 1).padStart(2, "0")} / ${flat.length}`;
  }

  function openLightbox(idx) {
    current = idx;
    renderLb();
    lb.hidden = false;
    document.body.style.overflow = "hidden";
  }
  function closeLightbox() {
    lb.hidden = true;
    document.body.style.overflow = "";
  }
  function step(dir) {
    current = (current + dir + flat.length) % flat.length;
    renderLb();
  }

  $("#lbClose").addEventListener("click", closeLightbox);
  $("#lbPrev").addEventListener("click", () => step(-1));
  $("#lbNext").addEventListener("click", () => step(1));
  $("#lbPrint").addEventListener("click", () => printSingle(current));
  lb.addEventListener("click", (e) => { if (e.target === lb) closeLightbox(); });
  document.addEventListener("keydown", (e) => {
    if (lb.hidden) return;
    if (e.key === "Escape") closeLightbox();
    if (e.key === "ArrowLeft") step(-1);
    if (e.key === "ArrowRight") step(1);
  });
})();
