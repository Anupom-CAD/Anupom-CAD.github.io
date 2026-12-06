// Picture viewer on project pages and the copy-email button.
// Without JavaScript every picture still opens as a file and every link still works.
(function () {
  var viewer = document.getElementById("viewer");
  var gallery = document.querySelector(".gallery");
  if (viewer && gallery && viewer.showModal) {
    var big = viewer.querySelector("img");
    var caption = viewer.querySelector(".caption");
    var position = viewer.querySelector(".position");
    var list = Array.prototype.slice.call(gallery.querySelectorAll("a.zoom"));
    var at = 0;
    var opener = null;

    function show(i) {
      at = (i + list.length) % list.length;
      var link = list[at];
      var text = link.parentNode.querySelector("figcaption").textContent;
      big.src = link.href;
      big.alt = text;
      caption.textContent = text;
      position.textContent = (at + 1) + " / " + list.length;
    }

    gallery.addEventListener("click", function (ev) {
      var link = ev.target.closest("a.zoom");
      if (!link) return;
      ev.preventDefault();
      opener = link;
      show(list.indexOf(link));
      viewer.showModal();
    });
    viewer.addEventListener("click", function (ev) {
      if (ev.target === viewer || ev.target.closest(".shut")) viewer.close();
      var step = ev.target.closest("[data-go]");
      if (step) show(at + Number(step.dataset.go));
    });
    viewer.addEventListener("keydown", function (ev) {
      if (ev.key === "ArrowLeft") show(at - 1);
      if (ev.key === "ArrowRight") show(at + 1);
    });
    viewer.addEventListener("close", function () { if (opener) opener.focus(); });
    if (list.length < 2) viewer.querySelectorAll("[data-go]").forEach(function (b) { b.hidden = true; });
  }

  var copy = document.querySelector(".copy-email");
  if (copy && navigator.clipboard) {
    copy.hidden = false;
    var label = copy.textContent;
    copy.addEventListener("click", function () {
      navigator.clipboard.writeText(copy.dataset.address).then(function () {
        copy.textContent = copy.dataset.done;
        setTimeout(function () { copy.textContent = label; }, 2000);
      });
    });
  }
})();
