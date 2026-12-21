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
      hint.textContent = "Tap or click the diagram to open it. Then pinch to zoom and drag to move.";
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
    // Inline fallback so the viewer still covers the screen if a phone holds an older stylesheet.
    overlay.style.cssText =
      "position:fixed;top:0;left:0;right:0;bottom:0;width:100%;height:100%;height:100dvh;z-index:1000;display:flex;flex-direction:column;background:var(--paper,#f4efe4);touch-action:none;";

    const close = button("Close", "Close diagram");
    close.className = "diagram-viewer-close";
    close.style.cssText =
      "position:absolute;top:calc(0.7rem + env(safe-area-inset-top, 0px));right:0.7rem;z-index:2;min-width:4.5rem;min-height:2.75rem;padding:0.45rem 0.9rem;font:inherit;";

    const stage = document.createElement("div");
    stage.className = "diagram-viewer-stage";
    const svg = source.cloneNode(true);
    svg.removeAttribute("style");
    svg.setAttribute("width", naturalWidth);
    svg.setAttribute("height", naturalHeight);
    svg.style.cssText = "position:absolute;top:0;left:0;max-width:none;transform-origin:0 0;";
    stage.appendChild(svg);
    stage.style.cssText = "position:relative;flex:1;overflow:hidden;touch-action:none;";
    overlay.append(stage, close);
    document.body.appendChild(overlay);
    lockPage();

    let scale = 1;
    let x = 0;
    let y = 0;
    let moved = false;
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

    stage.addEventListener("wheel", (event) => {
      event.preventDefault();
      const rect = stage.getBoundingClientRect();
      moved = true;
      zoomAt(event.deltaY < 0 ? 1.15 : 1 / 1.15, event.clientX - rect.left, event.clientY - rect.top);
    }, { passive: false });

    stage.addEventListener("pointerdown", (event) => {
      try {
        stage.setPointerCapture(event.pointerId);
      } catch (_error) {}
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
        moved = true;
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
        moved = true;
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
      window.removeEventListener("resize", onResize);
      overlay.remove();
      unlockPage();
      onClose();
    }
    function onKey(event) {
      if (event.key === "Escape") shut();
    }
    close.addEventListener("click", shut);
    document.addEventListener("keydown", onKey);
    function onResize() {
      if (!moved) fit();
    }
    window.addEventListener("resize", onResize);

    // Start with the whole diagram in view; the reader pinches or scrolls to zoom.
    fit();
    close.focus({ preventScroll: true });
    return { close: shut };
  }

  // iPhone Safari ignores overflow:hidden on the body, so pin the page in place instead.
  let lockedAt = 0;
  function lockPage() {
    lockedAt = window.scrollY;
    document.body.classList.add("diagram-open");
    document.body.style.position = "fixed";
    document.body.style.top = `-${lockedAt}px`;
    document.body.style.left = "0";
    document.body.style.right = "0";
  }
  function unlockPage() {
    document.body.classList.remove("diagram-open");
    document.body.style.position = "";
    document.body.style.top = "";
    document.body.style.left = "";
    document.body.style.right = "";
    window.scrollTo(0, lockedAt);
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
