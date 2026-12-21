(function () {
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
  function draw() {
    if (!window.mermaid) return;
    const dark = darkNow();
    if (dark === drawnFor) return;
    drawnFor = dark;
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
    window.mermaid.run({ nodes: blocks });
  }

  function start() {
    draw();
    new MutationObserver(draw).observe(document.documentElement, {
      attributes: true,
      attributeFilter: ["data-theme"],
    });
    window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", draw);
  }

  if (window.mermaid) {
    start();
  } else {
    window.addEventListener("load", start);
  }
})();
