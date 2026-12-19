const API_BASE_URL = "http://127.0.0.1:8000";

const TOPIC_CHIPS = [
  { id: "helen-alice", label: "Helen and Alice" },
  { id: "did", label: "DID" },
  { id: "capability", label: "capability" },
  { id: "content-head", label: "ContentHead" },
  { id: "wendy-link", label: "Wendy-link" },
  { id: "circle-of-trust", label: "Circle of Trust" },
  { id: "space-time", label: "space-time" },
  { id: "possibilia", label: "possibilia" },
  { id: "quantale", label: "Quantale" },
  { id: "scoped-close", label: "scoped close" },
  { id: "recorded-conflict", label: "conflict" },
  { id: "session", label: "session" },
  { id: "lean4-kernel", label: "Lean kernel" },
];

const selectedTopics = new Set(["helen-alice"]);

function $(id) {
  return document.getElementById(id);
}

function renderChips() {
  const host = $("topics");
  host.innerHTML = "";
  TOPIC_CHIPS.forEach((topic) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "chip";
    button.textContent = topic.label;
    button.setAttribute("aria-pressed", selectedTopics.has(topic.id) ? "true" : "false");
    button.addEventListener("click", () => {
      if (selectedTopics.has(topic.id)) {
        selectedTopics.delete(topic.id);
      } else {
        selectedTopics.add(topic.id);
      }
      renderChips();
    });
    host.appendChild(button);
  });
}

function payload() {
  return {
    role: $("role").value,
    topics: Array.from(selectedTopics),
    depth: $("depth").value,
    question: $("question").value.trim(),
  };
}

function escapeHtml(text) {
  return text
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;");
}

function renderMarkdown(markdown) {
  const lines = markdown.replaceAll("\r\n", "\n").split("\n");
  const html = [];
  let inList = false;
  let inQuote = false;
  let paragraph = [];

  const flushParagraph = () => {
    if (!paragraph.length) return;
    html.push(`<p>${inline(paragraph.join(" "))}</p>`);
    paragraph = [];
  };
  const closeList = () => {
    if (inList) {
      html.push("</ul>");
      inList = false;
    }
  };
  const closeQuote = () => {
    if (inQuote) {
      html.push("</blockquote>");
      inQuote = false;
    }
  };

  const inline = (text) =>
    escapeHtml(text)
      .replace(/`([^`]+)`/g, "<code>$1</code>")
      .replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>")
      .replace(/\*([^*]+)\*/g, "<em>$1</em>");

  lines.forEach((line) => {
    if (line.startsWith("<!--")) return;
    if (!line.trim()) {
      flushParagraph();
      closeList();
      closeQuote();
      return;
    }
    if (line.startsWith("> ")) {
      flushParagraph();
      closeList();
      if (!inQuote) {
        html.push("<blockquote>");
        inQuote = true;
      }
      html.push(`<p>${inline(line.slice(2))}</p>`);
      return;
    }
    closeQuote();
    if (line.startsWith("### ")) {
      flushParagraph();
      closeList();
      html.push(`<h3>${inline(line.slice(4))}</h3>`);
      return;
    }
    if (line.startsWith("## ")) {
      flushParagraph();
      closeList();
      html.push(`<h2>${inline(line.slice(3))}</h2>`);
      return;
    }
    if (line.startsWith("# ")) {
      flushParagraph();
      closeList();
      html.push(`<h1>${inline(line.slice(2))}</h1>`);
      return;
    }
    if (line.startsWith("- ")) {
      flushParagraph();
      if (!inList) {
        html.push("<ul>");
        inList = true;
      }
      html.push(`<li>${inline(line.slice(2))}</li>`);
      return;
    }
    closeList();
    paragraph.push(line.trim());
  });
  flushParagraph();
  closeList();
  closeQuote();
  return html.join("\n");
}

async function buildBriefing(event) {
  event.preventDefault();
  const status = $("status");
  const meta = $("meta");
  const briefing = $("briefing");
  const pdf = $("pdf");
  status.textContent = "Walking the concept graph…";
  pdf.disabled = true;
  try {
    const response = await fetch(`${API_BASE_URL}/synthesize`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload()),
    });
    if (!response.ok) {
      const detail = await response.text();
      throw new Error(detail || `HTTP ${response.status}`);
    }
    const data = await response.json();
    briefing.innerHTML = renderMarkdown(data.markdown || "");
    briefing.hidden = false;
    meta.hidden = false;
    meta.textContent = `Mode: ${data.mode}. Bricks: ${(data.bricks || []).join(", ")}. Prerequisites pulled: ${(data.prerequisites || []).join(", ") || "none"}.`;
    status.textContent = data.cached ? "Served from the in-memory cache." : "Briefing ready.";
    pdf.disabled = false;
  } catch (error) {
    status.textContent = `Could not reach the synthesis service at ${API_BASE_URL}. ${error.message}`;
  }
}

async function downloadPdf() {
  const status = $("status");
  status.textContent = "Rendering PDF…";
  try {
    const response = await fetch(`${API_BASE_URL}/synthesize/pdf`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload()),
    });
    if (!response.ok) {
      throw new Error(await response.text());
    }
    const blob = await response.blob();
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.href = url;
    link.download = "project-concrete-dec-26-briefing.pdf";
    link.click();
    URL.revokeObjectURL(url);
    status.textContent = "PDF downloaded.";
  } catch (error) {
    status.textContent = `PDF download failed. ${error.message}`;
  }
}

renderChips();
$("builder").addEventListener("submit", buildBriefing);
$("pdf").addEventListener("click", downloadPdf);
