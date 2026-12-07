/* =========================================================
   jSchools Code Lab — live HTML/CSS/JS playground
   Everything runs locally inside a sandboxed iframe.
   ========================================================= */

(function () {
  "use strict";

  const $ = (selector, scope) => (scope || document).querySelector(selector);
  const $$ = (selector, scope) => Array.from((scope || document).querySelectorAll(selector));

  const frame = $("#labPreview");
  const htmlArea = $("#labHtml");
  const cssArea = $("#labCss");
  const jsArea = $("#labJs");
  const consoleBox = $("#labConsoleOutput");
  const status = $("[data-lab-status]");
  const runButton = $("[data-lab-run]");
  const resetButton = $("[data-lab-reset]");
  const clearButton = $("[data-console-clear]");
  if (!frame || !htmlArea || !cssArea || !jsArea) return;

  const STORAGE_KEY = "jschools-lab-code-v1";
  let saveTimer = null;

  function setStatus(text, busy) {
    if (!status) return;
    status.textContent = text || "";
    const dot = $(".status-dot", status);
    if (dot) dot.style.background = busy ? "#ffd447" : "#32c6a4";
  }

  function consoleLine(text, kind) {
    if (!consoleBox) return;
    const line = document.createElement("div");
    line.className = kind === "error" ? "console-error" : "";
    line.textContent = text;
    consoleBox.appendChild(line);
    consoleBox.scrollTop = consoleBox.scrollHeight;
  }

  function clearConsole() {
    if (consoleBox) {
      consoleBox.innerHTML = '<span class="console-muted">Console ready. Use console.log() in your JavaScript to print here.</span>';
    }
  }

  function readSaved() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return null;
      const parsed = JSON.parse(raw);
      if (parsed && typeof parsed === "object") return parsed;
    } catch (error) {
      return null;
    }
    return null;
  }

  function saveCode() {
    try {
      localStorage.setItem(
        STORAGE_KEY,
        JSON.stringify({
          html: htmlArea.value,
          css: cssArea.value,
          js: jsArea.value
        })
      );
      setStatus("Saved in this browser", false);
    } catch (error) {
      setStatus("Preview running — can't save here", false);
    }
  }

  function friendlyValue(value) {
    if (typeof value === "string") return value;
    if (value === null) return "null";
    if (typeof value === "undefined") return "undefined";
    if (typeof value === "object") {
      try {
        return JSON.stringify(value);
      } catch (error) {
        return String(value);
      }
    }
    return String(value);
  }

  function buildDocument() {
    const nonce = Date.now();
    const safeJs = jsArea.value.replace(/<\/script/gi, "<\\/script");
    return (
      "<!DOCTYPE html><html lang=\"en\"><head><meta charset=\"utf-8\">" +
      "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">" +
      "<style>" + cssArea.value + "\n/* lab run " + nonce + " */</style></head><body>" +
      htmlArea.value +
      "<script>\n" +
      "(function(){\n" +
      "  var send = function(kind, text){ parent.postMessage({ type: 'jschools-lab', kind: kind, text: text }, '*'); };\n" +
      "  var originalLog = console.log;\n" +
      "  var friendly = function(value){\n" +
      "    if (typeof value === 'object' && value !== null) { try { return JSON.stringify(value); } catch(e) { return String(value); } }\n" +
      "    return String(value);\n" +
      "  };\n" +
      "  console.log = function(){ send('log', Array.prototype.map.call(arguments, friendly).join(' ')); originalLog.apply(console, arguments); };\n" +
      "  window.addEventListener('error', function(event){ send('error', 'Error: ' + event.message); });\n" +
      "  window.addEventListener('unhandledrejection', function(event){ send('error', 'Promise error: ' + event.reason); });\n" +
      "})();\n" +
      "<\/script><script>\n" +
      safeJs +
      "\n<\/script></body></html>"
    );
  }

  function run() {
    clearConsole();
    frame.srcdoc = buildDocument();
    setStatus("Preview updated", false);
  }

  function scheduleSave() {
    setStatus("Saving…", true);
    window.clearTimeout(saveTimer);
    saveTimer = window.setTimeout(() => {
      saveCode();
      run();
      setStatus("Saved — preview updated", false);
    }, 700);
  }

  [htmlArea, cssArea, jsArea].forEach((area) => {
    area.addEventListener("input", scheduleSave);
  });

  if (runButton) {
    runButton.addEventListener("click", () => {
      saveCode();
      run();
    });
  }

  if (resetButton) {
    resetButton.addEventListener("click", () => {
      const sure = window.confirm("Restore the starter code? Your current experiment will be replaced.");
      if (!sure) return;
      htmlArea.value = htmlArea.defaultValue;
      cssArea.value = cssArea.defaultValue;
      jsArea.value = jsArea.defaultValue;
      try {
        localStorage.removeItem(STORAGE_KEY);
      } catch (error) {
        /* ignore */
      }
      saveCode();
      run();
      setStatus("Starter code restored", false);
    });
  }

  if (clearButton) {
    clearButton.addEventListener("click", clearConsole);
  }

  window.addEventListener("message", (event) => {
    if (event.source !== frame.contentWindow) return;
    const data = event.data;
    if (!data || data.type !== "jschools-lab") return;
    consoleLine(String(data.text), data.kind === "error" ? "error" : "log");
  });

  /* Tabs */
  const tabs = $$("[data-editor-tab]");
  const panes = $$("[data-editor-pane]");
  tabs.forEach((tab) => {
    tab.addEventListener("click", () => {
      const target = tab.dataset.editorTab;
      tabs.forEach((other) => {
        const active = other === tab;
        other.setAttribute("aria-selected", String(active));
        other.tabIndex = active ? 0 : -1;
      });
      panes.forEach((pane) => {
        pane.hidden = pane.dataset.editorPane !== target;
      });
      const activePane = panes.find((pane) => pane.dataset.editorPane === target);
      if (activePane) {
        const area = $("textarea", activePane);
        if (area) area.focus();
      }
    });
  });

  /* Ctrl/Cmd + Enter runs the code */
  document.addEventListener("keydown", (event) => {
    if ((event.ctrlKey || event.metaKey) && event.key === "Enter") {
      event.preventDefault();
      saveCode();
      run();
    }
  });

  /* Boot */
  clearConsole();
  const saved = readSaved();
  if (saved) {
    if (typeof saved.html === "string") htmlArea.value = saved.html;
    if (typeof saved.css === "string") cssArea.value = saved.css;
    if (typeof saved.js === "string") jsArea.value = saved.js;
    setStatus("Your saved experiment loaded", false);
  } else {
    setStatus("Starter code loaded", false);
  }
  run();
})();
