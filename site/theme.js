(function () {
  const KEY = "concrete-theme";
  const ORDER = ["system", "light", "dark"];
  const LABELS = { system: "Theme: system", light: "Theme: light", dark: "Theme: dark" };

  function stored() {
    try {
      const value = localStorage.getItem(KEY);
      return ORDER.includes(value) ? value : "system";
    } catch (_error) {
      return "system";
    }
  }

  function apply(choice) {
    if (choice === "system") {
      document.documentElement.removeAttribute("data-theme");
    } else {
      document.documentElement.setAttribute("data-theme", choice);
    }
  }

  apply(stored());

  document.addEventListener("DOMContentLoaded", () => {
    const nav = document.querySelector(".masthead .nav");
    if (!nav) return;
    const button = document.createElement("button");
    button.type = "button";
    button.className = "theme-toggle";
    const render = (choice) => {
      button.textContent = LABELS[choice];
      button.setAttribute("aria-label", `${LABELS[choice]}. Change colour theme.`);
    };
    render(stored());
    button.addEventListener("click", () => {
      const next = ORDER[(ORDER.indexOf(stored()) + 1) % ORDER.length];
      try {
        localStorage.setItem(KEY, next);
      } catch (_error) {}
      apply(next);
      render(next);
    });
    nav.appendChild(button);
  });
})();
