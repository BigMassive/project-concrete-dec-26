const API_BASE_URL = window.CONCRETE_API_BASE_URL || "http://127.0.0.1:8001";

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
  { id: "recorded-conflict", label: "conflict" },
  { id: "session", label: "session" },
  { id: "documentation", label: "documentation" },
];

const EXAMPLE_PROMPTS = [
  "Explain ContentHead, and say what Alice's first authoring does to the head.",
  "Alice tries to run W1 and is refused. What should the console show?",
  "Compare data and information. Include who may read each kind.",
  "How does this documentation work, and how should I use it later to remind myself?",
];

const selectedTopics = new Set();

function $(id) {
  return document.getElementById(id);
}

function renderChips() {
  const host = $("topics");
  if (!host) return;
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

function renderExamples() {
  const host = $("examples");
  if (!host) return;
  host.innerHTML = "";
  EXAMPLE_PROMPTS.forEach((text) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "chip";
    button.textContent = text;
    button.addEventListener("click", () => {
      $("prompt").value = text;
      $("prompt").focus();
    });
    host.appendChild(button);
  });
}

function payload() {
  const prompt = $("prompt").value.trim();
  return {
    topics: Array.from(selectedTopics),
    depth: $("depth").value,
    prompt,
    question: prompt,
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
  let inOlist = false;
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
    if (inOlist) {
      html.push("</ol>");
      inOlist = false;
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
      if (inOlist) closeList();
      if (!inList) {
        html.push("<ul>");
        inList = true;
      }
      html.push(`<li>${inline(line.slice(2))}</li>`);
      return;
    }
    const numbered = line.match(/^\d+\.\s+(.*)$/);
    if (numbered) {
      flushParagraph();
      if (inList) closeList();
      if (!inOlist) {
        html.push("<ol>");
        inOlist = true;
      }
      html.push(`<li>${inline(numbered[1])}</li>`);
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

async function refreshMode() {
  const status = $("status");
  if (!status) return;
  try {
    const response = await fetch(`${API_BASE_URL}/health`);
    if (!response.ok) return;
    const data = await response.json();
    if (data.mode === "offline") {
      status.textContent = "Generator is in offline mode. Live generation needs a Gemini key stored outside the repository.";
    } else {
      status.textContent = "Generator is live.";
    }
  } catch (_error) {
    status.textContent = `Static pages still work. Start the synthesis service at ${API_BASE_URL} to generate answers.`;
  }
}

async function buildBriefing(event) {
  event.preventDefault();
  const status = $("status");
  const meta = $("meta");
  const briefing = $("briefing");
  const pdf = $("pdf");
  const body = payload();
  if (!body.prompt) {
    status.textContent = "Write a documentation prompt first.";
    return;
  }
  status.textContent = "Generating documentation…";
  pdf.disabled = true;
  try {
    const response = await fetch(`${API_BASE_URL}/synthesize`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    });
    if (!response.ok) {
      const detail = await response.text();
      throw new Error(detail || `HTTP ${response.status}`);
    }
    const data = await response.json();
    briefing.innerHTML = renderMarkdown(data.markdown || "");
    briefing.hidden = false;
    meta.hidden = false;
    meta.textContent = `Mode: ${data.mode}. ConceptNotes: ${(data.concept_notes || []).join(", ")}. Prerequisites pulled: ${(data.prerequisites || []).join(", ") || "none"}.`;
    status.textContent = data.cached ? "Served from the in-memory cache." : "Documentation ready.";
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

async function copyPrompt() {
  const block = $("external-prompt");
  const button = $("copy-prompt");
  if (!block || !button) return;
  try {
    await navigator.clipboard.writeText(block.textContent);
    button.textContent = "Copied";
  } catch (_error) {
    button.textContent = "Copy failed";
  }
}

renderChips();
renderExamples();
refreshMode();
if ($("builder")) $("builder").addEventListener("submit", buildBriefing);
if ($("pdf")) $("pdf").addEventListener("click", downloadPdf);
if ($("copy-prompt")) $("copy-prompt").addEventListener("click", copyPrompt);
