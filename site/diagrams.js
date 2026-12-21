(function () {
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }

  function boot() {
  const blocks = Array.from(document.querySelectorAll("pre.mermaid"));
  if (!blocks.length) return;
  blocks.forEach((block) => {
    block.dataset.source = block.textContent;
  });

  function darkNow() {
    const chosen = document.documentElement.getAttribute("data-theme");
    if (chosen) return chosen === "dark";
    return window.matchMedia("(prefers-color-scheme: dark)").matches;
  }

  let drawnFor = null;
  let viewer = null;

  function draw() {
    if (!window.mermaid) return;
    const dark = darkNow();
    if (dark === drawnFor) return;
    drawnFor = dark;
    if (viewer) viewer.close();
    blocks.forEach((block) => {
      block.removeAttribute("data-processed");
      block.textContent = block.dataset.source;
    });
    window.mermaid.initialize({
      startOnLoad: false,
      securityLevel: "strict",
      theme: dark ? "dark" : "neutral",
      fontFamily: '"Avenir Next", "Segoe UI", system-ui, sans-serif',
    });
    // mermaid marks each block processed before its run promise settles, so poll for the SVG.
    let tries = 0;
    const attach = () => {
      const ready = blocks.every((block) => block.querySelector("svg"));
      if (ready || tries++ > 40) {
        blocks.forEach(makeOpenable);
      } else {
        setTimeout(attach, 100);
      }
    };
    Promise.resolve(window.mermaid.run({ nodes: blocks })).then(attach, attach);
  }

  function makeOpenable(block) {
    if (!block.querySelector("svg") || block.dataset.openable) return;
    block.dataset.openable = "true";
    block.setAttribute("role", "button");
    block.setAttribute("tabindex", "0");
    block.setAttribute("aria-label", "Open diagram full size");
    block.addEventListener("click", () => openViewer(block));
    block.addEventListener("keydown", (event) => {
      if (event.key === "Enter" || event.key === " ") {
        event.preventDefault();
        openViewer(block);
      }
    });
    if (!block.nextElementSibling || !block.nextElementSibling.classList.contains("diagram-hint")) {
      const hint = document.createElement("p");
      hint.className = "diagram-hint";
      hint.textContent = "Tap or click the diagram to open it full size.";
      block.after(hint);
    }
  }

  function openViewer(block) {
    const source = block.querySelector("svg");
    if (!source) return;
    viewer = createViewer(source, () => {
      viewer = null;
      block.focus();
    });
  }

  function createViewer(source, onClose) {
    const box = source.viewBox && source.viewBox.baseVal;
    const naturalWidth = box && box.width ? box.width : source.getBoundingClientRect().width;
    const naturalHeight = box && box.height ? box.height : source.getBoundingClientRect().height;

    const overlay = document.createElement("div");
    overlay.className = "diagram-viewer";
    overlay.setAttribute("role", "dialog");
    overlay.setAttribute("aria-modal", "true");
    overlay.setAttribute("aria-label", "Diagram, full size");

    const bar = document.createElement("div");
    bar.className = "diagram-viewer-bar";
    const help = document.createElement("span");
    help.className = "diagram-viewer-help";
    help.textContent = "Pinch or scroll to zoom. Drag to move.";
    const zoomOut = button("−", "Zoom out");
    const zoomIn = button("+", "Zoom in");
    const reset = button("Fit", "Fit diagram to screen");
    const close = button("Close", "Close diagram");
    bar.append(help, zoomOut, zoomIn, reset, close);

    const stage = document.createElement("div");
    stage.className = "diagram-viewer-stage";
    const svg = source.cloneNode(true);
    svg.removeAttribute("style");
    svg.setAttribute("width", naturalWidth);
    svg.setAttribute("height", naturalHeight);
    stage.appendChild(svg);
    overlay.append(bar, stage);
    document.body.appendChild(overlay);
    document.body.classList.add("diagram-open");

    let scale = 1;
    let x = 0;
    let y = 0;
    const pointers = new Map();
    let pinchStart = null;

    function apply() {
      svg.style.transform = `translate(${x}px, ${y}px) scale(${scale})`;
    }

    function fit() {
      const rect = stage.getBoundingClientRect();
      scale = Math.min(rect.width / naturalWidth, rect.height / naturalHeight, 1) * 0.96;
      centreAt(scale);
    }

    // Open at full size when the diagram is wider than the screen, so labels stay readable.
    function openAt() {
      const rect = stage.getBoundingClientRect();
      const fitted = Math.min(rect.width / naturalWidth, rect.height / naturalHeight, 1) * 0.96;
      scale = naturalWidth > rect.width ? Math.max(fitted, Math.min(1, rect.height / naturalHeight)) : fitted;
      centreAt(scale);
    }

    function centreAt(next) {
      const rect = stage.getBoundingClientRect();
      scale = next;
      x = (rect.width - naturalWidth * scale) / 2;
      y = (rect.height - naturalHeight * scale) / 2;
      apply();
    }

    function zoomAt(factor, cx, cy) {
      const next = Math.min(8, Math.max(0.2, scale * factor));
      const ratio = next / scale;
      x = cx - (cx - x) * ratio;
      y = cy - (cy - y) * ratio;
      scale = next;
      apply();
    }

    function centre() {
      const rect = stage.getBoundingClientRect();
      return [rect.width / 2, rect.height / 2];
    }

    zoomIn.addEventListener("click", () => zoomAt(1.4, ...centre()));
    zoomOut.addEventListener("click", () => zoomAt(1 / 1.4, ...centre()));
    reset.addEventListener("click", fit);

    stage.addEventListener("wheel", (event) => {
      event.preventDefault();
      const rect = stage.getBoundingClientRect();
      zoomAt(event.deltaY < 0 ? 1.15 : 1 / 1.15, event.clientX - rect.left, event.clientY - rect.top);
    }, { passive: false });

    stage.addEventListener("pointerdown", (event) => {
      stage.setPointerCapture(event.pointerId);
      pointers.set(event.pointerId, [event.clientX, event.clientY]);
      if (pointers.size === 2) pinchStart = pinchState();
    });
    stage.addEventListener("pointermove", (event) => {
      if (!pointers.has(event.pointerId)) return;
      const previous = pointers.get(event.pointerId);
      pointers.set(event.pointerId, [event.clientX, event.clientY]);
      if (pointers.size === 1) {
        x += event.clientX - previous[0];
        y += event.clientY - previous[1];
        apply();
      } else if (pointers.size === 2 && pinchStart) {
        const now = pinchState();
        const rect = stage.getBoundingClientRect();
        const target = Math.min(8, Math.max(0.2, pinchStart.scale * (now.distance / pinchStart.distance)));
        const anchorX = (pinchStart.midX - rect.left - pinchStart.x) / pinchStart.scale;
        const anchorY = (pinchStart.midY - rect.top - pinchStart.y) / pinchStart.scale;
        x = now.midX - rect.left - anchorX * target;
        y = now.midY - rect.top - anchorY * target;
        scale = target;
        apply();
      }
    });
    function endPointer(event) {
      pointers.delete(event.pointerId);
      pinchStart = pointers.size === 2 ? pinchState() : null;
    }
    stage.addEventListener("pointerup", endPointer);
    stage.addEventListener("pointercancel", endPointer);

    function pinchState() {
      const [a, b] = Array.from(pointers.values());
      return {
        distance: Math.hypot(a[0] - b[0], a[1] - b[1]) || 1,
        midX: (a[0] + b[0]) / 2,
        midY: (a[1] + b[1]) / 2,
        scale,
        x,
        y,
      };
    }

    function shut() {
      document.removeEventListener("keydown", onKey);
      window.removeEventListener("resize", fit);
      overlay.remove();
      document.body.classList.remove("diagram-open");
      onClose();
    }
    function onKey(event) {
      if (event.key === "Escape") shut();
      if (event.key === "+" || event.key === "=") zoomAt(1.4, ...centre());
      if (event.key === "-") zoomAt(1 / 1.4, ...centre());
    }
    close.addEventListener("click", shut);
    document.addEventListener("keydown", onKey);
    window.addEventListener("resize", fit);

    openAt();
    close.focus();
    return { close: shut };
  }

  function button(text, label) {
    const element = document.createElement("button");
    element.type = "button";
    element.textContent = text;
    element.setAttribute("aria-label", label);
    return element;
  }

  function start() {
    draw();
    new MutationObserver(draw).observe(document.documentElement, {
      attributes: true,
      attributeFilter: ["data-theme"],
    });
    window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", draw);
  }

  // The mermaid library loads from a CDN and may arrive after this script or after window load.
  (function waitForMermaid() {
    if (window.mermaid) {
      start();
    } else {
      setTimeout(waitForMermaid, 50);
    }
  })();
  }
})();
