// Carrevo frontend controller: Auth guard, session management,
// chat stream, interactive roadmaps, markdown rendering, and Web Speech API.

requireAuth(); // Redirects to login.html if not authenticated

// DOM Elements
const chatWindow = document.getElementById("chat-window");
const welcomeScreen = document.getElementById("welcome-screen");
const form = document.getElementById("input-form");
const textInput = document.getElementById("text-input");
const sendBtn = document.getElementById("send-btn");
const micBtn = document.getElementById("mic-btn");
const voiceToggle = document.getElementById("voice-toggle");
const voiceIcon = document.getElementById("voice-icon");
const voiceLabel = document.getElementById("voice-label");
const statusLine = document.getElementById("status-line");
const usernameLabel = document.getElementById("username-label");
const userAvatar = document.getElementById("user-avatar");
const logoutBtn = document.getElementById("logout-btn");
const newChatBtn = document.getElementById("new-chat-btn");
const menuToggle = document.getElementById("menu-toggle");
const sidebar = document.getElementById("sidebar");
const sidebarBackdrop = document.getElementById("sidebar-backdrop");
const appModeBadge = document.getElementById("app-mode-badge");
const ttsControls = document.getElementById("tts-controls");
const ttsPauseBtn = document.getElementById("tts-pause-btn");
const ttsStopBtn = document.getElementById("tts-stop-btn");
const voiceAutoSendToggle = document.getElementById("voice-autosend-toggle");

// State
let sessionId = sessionStorage.getItem("carrevo_session") || crypto.randomUUID();
sessionStorage.setItem("carrevo_session", sessionId);
let voiceOutputEnabled = true;
let sending = false;
let deletingSessionId = null;
let speechSttEnabled = false;
let autoSendVoice = localStorage.getItem("carrevo_voice_autosend") !== "false";

if (voiceAutoSendToggle) {
  voiceAutoSendToggle.checked = autoSendVoice;
  voiceAutoSendToggle.addEventListener("change", () => {
    autoSendVoice = voiceAutoSendToggle.checked;
    localStorage.setItem("carrevo_voice_autosend", String(autoSendVoice));
  });
}

// Render current user profile
const currentUser = getUser();
if (currentUser) {
  if (usernameLabel) usernameLabel.textContent = currentUser.username || "Learner";
  if (userAvatar) {
    userAvatar.textContent = (currentUser.username || "U").charAt(0).toUpperCase();
  }
}

// Fetch AI, Search & STT mode status
async function checkSystemMode() {
  try {
    const res = await apiFetch("/health");
    const data = await readApiJson(res);
    if (data.ai_status) {
      speechSttEnabled = Boolean(data.ai_status.speech_stt_configured);
    }
    if (appModeBadge && data.ai_status) {
      const searchActive = Boolean(data.search_configured);
      if (data.ai_status.is_configured && data.ai_status.ai_enabled) {
        const providerLabel = data.ai_status.provider === "gemini"
          ? "Gemini AI"
          : data.ai_status.provider === "groq" ? "Groq AI" : "AI Mode";
        appModeBadge.textContent = searchActive ? `${providerLabel} + Web` : providerLabel;
        appModeBadge.style.color = "#10b981";
        appModeBadge.style.borderColor = "rgba(16, 185, 129, 0.4)";
      } else {
        appModeBadge.textContent = searchActive ? "Local + Web" : "Local Mode";
        appModeBadge.style.color = "#06b6d4";
        appModeBadge.style.borderColor = "rgba(6, 182, 212, 0.4)";
      }
    }
  } catch (err) {
    console.warn("Could not check system mode", err);
  }
}
checkSystemMode();

// Mobile sidebar drawer
if (menuToggle && sidebar && sidebarBackdrop) {
  menuToggle.addEventListener("click", () => {
    sidebar.classList.toggle("open");
    sidebarBackdrop.classList.toggle("active");
  });
  sidebarBackdrop.addEventListener("click", () => {
    sidebar.classList.remove("open");
    sidebarBackdrop.classList.remove("active");
  });
}

// Logout handler
logoutBtn.addEventListener("click", async () => {
  logoutBtn.disabled = true;
  if (typeof cleanupVoiceResources === "function") cleanupVoiceResources();
  if (typeof stopSpeaking === "function") stopSpeaking();
  try {
    await authFetch("/auth/logout", { method: "POST" });
  } catch (err) {
    console.error("Could not revoke session on server", err);
  } finally {
    clearSession();
    window.location.href = "login.html";
  }
});

function startNewChat(statusMessage = "Started a new conversation.") {
  if (typeof cleanupVoiceResources === "function") cleanupVoiceResources();
  if (typeof stopSpeaking === "function") stopSpeaking();
  sessionId = crypto.randomUUID();
  sessionStorage.setItem("carrevo_session", sessionId);
  
  // Clear active styling in sidebar
  document.querySelectorAll(".history-item").forEach((el) => el.classList.remove("active"));

  // Clear chat window and show welcome screen
  chatWindow.innerHTML = "";
  if (welcomeScreen) {
    chatWindow.appendChild(welcomeScreen);
    welcomeScreen.style.display = "block";
  }
  statusLine.textContent = statusMessage;
  setTimeout(() => {
    if (statusLine.textContent === statusMessage) statusLine.textContent = "";
  }, 2000);
  // Refresh sidebar so previous conversation appears in list
  loadSidebarConversations();
  textInput.focus();
}

// New Chat button
newChatBtn.addEventListener("click", () => startNewChat());

// Helper: Safe Markdown parser for chat responses
function renderMarkdown(text) {
  if (!text) return "";

  const codeBlocks = [];
  const inlineCodes = [];

  // Extract fenced code blocks before escaping/inline formatting
  let raw = String(text).replace(/```([a-zA-Z0-9_+-]*)\r?\n([\s\S]*?)```/g, (_match, lang, code) => {
    const language = (lang || "code").replace(/[^a-zA-Z0-9_+-]/g, "") || "code";
    const escapedCode = code
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .trim();
    const token = `@@CODE_BLOCK_${codeBlocks.length}@@`;
    codeBlocks.push(`
      <div class="code-container">
        <div class="code-header">
          <span>${language}</span>
          <button type="button" class="btn-copy-code" onclick="copyCodeBlock(this)">📋 Copy</button>
        </div>
        <pre><code>${escapedCode}</code></pre>
      </div>
    `);
    return token;
  });

  // Escape HTML on remaining text
  let html = raw
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");

  // Extract inline code
  html = html.replace(/`([^`\n]+)`/g, (_m, code) => {
    const token = `@@INLINE_CODE_${inlineCodes.length}@@`;
    inlineCodes.push(`<code>${code}</code>`);
    return token;
  });

  // Safe clickable markdown links [title](https://...)
  html = html.replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, (_m, label, url) => {
    return `<a href="${url}" target="_blank" rel="noopener noreferrer" class="bubble-link">${label}</a>`;
  });

  // Headings
  html = html.replace(/^#### (.*$)/gim, "<h4>$1</h4>");
  html = html.replace(/^### (.*$)/gim, "<h3>$1</h3>");
  html = html.replace(/^## (.*$)/gim, "<h3>$1</h3>");

  // Horizontal rules
  html = html.replace(/^\s*(?:-{3,}|\*{3,})\s*$/gm, "<hr class=\"md-hr\">");

  // Blockquotes
  html = html.replace(/^&gt; (.*$)/gim, "<blockquote>$1</blockquote>");

  // Bold & Italic
  html = html.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
  html = html.replace(/(^|\s)\*([^*\n]+)\*(?=\s|[.,!?;:]|$)/g, "$1<em>$2</em>");

  // Group bullet lists, numbered lists, and Markdown tables line-by-line
  const lines = html.split(/\r?\n/);
  const out = [];
  let listType = null;
  let inTable = false;
  let tableHasHeader = false;

  const closeList = () => {
    if (listType) {
      out.push(`</${listType}>`);
      listType = null;
    }
  };

  const closeTable = () => {
    if (inTable) {
      out.push("</tbody></table></div>");
      inTable = false;
      tableHasHeader = false;
    }
  };

  for (let idx = 0; idx < lines.length; idx++) {
    const line = lines[idx];
    const isTableRow = /^\s*\|.+\|\s*$/.test(line);
    const isTableSep = /^\s*\|(?:\s*:?-{2,}:?\s*\|)+\s*$/.test(line);

    if (isTableRow) {
      closeList();
      if (isTableSep) {
        continue;
      }
      const cells = line.trim().slice(1, -1).split("|").map((c) => c.trim().replace(/&lt;br\s*\/?&gt;/gi, "<br>"));
      const nextIsSep = idx + 1 < lines.length && /^\s*\|(?:\s*:?-{2,}:?\s*\|)+\s*$/.test(lines[idx + 1]);
      if (!inTable) {
        out.push('<div class="md-table-wrap"><table class="md-table">');
        inTable = true;
        if (nextIsSep) {
          out.push("<thead><tr>" + cells.map((c) => `<th>${c}</th>`).join("") + "</tr></thead><tbody>");
          tableHasHeader = true;
        } else {
          out.push("<tbody><tr>" + cells.map((c) => `<td>${c}</td>`).join("") + "</tr>");
        }
      } else {
        out.push("<tr>" + cells.map((c) => `<td>${c}</td>`).join("") + "</tr>");
      }
      continue;
    }

    closeTable();
    const ulMatch = line.match(/^\s*[-*]\s+(.+)$/);
    const olMatch = line.match(/^\s*\d+\.\s+(.+)$/);
    if (ulMatch) {
      if (listType !== "ul") {
        closeList();
        out.push("<ul>");
        listType = "ul";
      }
      out.push(`<li>${ulMatch[1]}</li>`);
    } else if (olMatch) {
      if (listType !== "ol") {
        closeList();
        out.push("<ol>");
        listType = "ol";
      }
      out.push(`<li>${olMatch[1]}</li>`);
    } else {
      closeList();
      out.push(line);
    }
  }
  closeTable();
  closeList();
  html = out.join("\n");

  // Paragraph breaks
  html = html.replace(/\n\n+/g, "</p><p>");
  html = `<p>${html}</p>`;
  html = html.replace(/<p>\s*(<(?:h3|h4|ul|ol|blockquote|div|hr)[^>]*>)/g, "$1");
  html = html.replace(/(<\/(?:h3|h4|ul|ol|blockquote|div)>|<hr[^>]*>)\s*<\/p>/g, "$1");
  html = html.replace(/<p>\s*<\/p>/g, "");
  html = html.replace(/\n/g, "<br>");

  // Restore inline code and code blocks
  inlineCodes.forEach((snippet, i) => {
    html = html.replace(`@@INLINE_CODE_${i}@@`, () => snippet);
  });
  codeBlocks.forEach((block, i) => {
    html = html.replace(`@@CODE_BLOCK_${i}@@`, () => block);
  });

  return html;
}

window.copyCodeBlock = function(btn) {
  const codeContainer = btn.closest(".code-container");
  if (!codeContainer) return;
  const codeEl = codeContainer.querySelector("pre code");
  if (!codeEl) return;
  navigator.clipboard.writeText(codeEl.textContent).then(() => {
    const orig = btn.textContent;
    btn.textContent = "✅ Copied!";
    setTimeout(() => { btn.textContent = orig; }, 2000);
  });
};

window.copyMessageText = function(btn) {
  const msgRow = btn.closest(".msg-row");
  if (!msgRow) return;
  const bubble = msgRow.querySelector(".bubble");
  if (!bubble) return;
  navigator.clipboard.writeText(bubble.innerText).then(() => {
    const orig = btn.innerHTML;
    btn.innerHTML = "✅ Copied";
    setTimeout(() => { btn.innerHTML = orig; }, 2000);
  });
};

// ---------- Render Chat Message ----------
function addMessage(text, sender, options = {}) {
  const { sources, recommendations, roadmapData, modeLabel, scrollMode = "bottom" } = options;
  if (welcomeScreen) welcomeScreen.style.display = "none";

  const row = document.createElement("div");
  row.className = `msg-row ${sender}`;

  const avatar = document.createElement("div");
  avatar.className = "msg-avatar";
  avatar.textContent = sender === "user" ? (currentUser?.username?.charAt(0) || "U").toUpperCase() : "C";
  row.appendChild(avatar);

  const content = document.createElement("div");
  content.className = "msg-content";

  const bubble = document.createElement("div");
  bubble.className = "bubble";

  if (sender === "user") {
    bubble.textContent = text;
  } else {
    bubble.innerHTML = renderMarkdown(text);
  }
  content.appendChild(bubble);

  // Bot actions: Copy Response + Listen / Stop TTS button
  if (sender === "bot") {
    const actions = document.createElement("div");
    actions.className = "msg-actions";

    const copyBtn = document.createElement("button");
    copyBtn.type = "button";
    copyBtn.className = "msg-action-btn";
    copyBtn.textContent = "📋 Copy";
    copyBtn.addEventListener("click", () => window.copyMessageText(copyBtn));
    actions.appendChild(copyBtn);

    if ("speechSynthesis" in window && typeof SpeechSynthesisUtterance === "function") {
      const listenBtn = document.createElement("button");
      listenBtn.type = "button";
      listenBtn.className = "msg-action-btn msg-listen-btn";
      listenBtn.textContent = "🔊 Listen";
      listenBtn.title = "Read this answer aloud";
      listenBtn.addEventListener("click", () => {
        if (activeSpeakButton === listenBtn && ttsActive) {
          stopSpeaking();
        } else {
          speak(text, listenBtn, true);
        }
      });
      actions.appendChild(listenBtn);
    }

    if (modeLabel) {
      const pill = document.createElement("span");
      pill.className = "msg-mode-pill";
      pill.textContent = modeLabel;
      actions.appendChild(pill);
    }

    content.appendChild(actions);
  }

  // Interactive Roadmap Card Widget
  if (roadmapData && Array.isArray(roadmapData.roadmap) && roadmapData.roadmap.length) {
    const widget = createInteractiveRoadmapWidget(roadmapData);
    content.appendChild(widget);
  }

  // Career Recommendations Cards
  if (Array.isArray(recommendations) && recommendations.length) {
    const recBox = document.createElement("div");
    recBox.className = "recommendations-box";
    recommendations.forEach(rec => {
      const card = document.createElement("div");
      card.className = "career-card";
      const matched = Array.isArray(rec.matched_skills) ? rec.matched_skills : [];
      const missing = Array.isArray(rec.missing_skills) ? rec.missing_skills : [];
      
      card.innerHTML = `
        <div class="career-card-top">
          <span class="career-title">${rec.title}</span>
          <span class="match-badge">${rec.match_score}% match</span>
        </div>
        <div class="career-desc">${rec.description || ""}</div>
        <div style="font-size: 0.78rem; color: var(--text-dim); margin-bottom: 4px;">
          Est. Salary: <strong style="color: var(--text-main);">${rec.avg_salary_range || "Market Rate"}</strong>
        </div>
        <div class="skills-tags">
          ${matched.map(s => `<span class="skill-tag known">✓ ${s}</span>`).join("")}
          ${missing.map(s => `<span class="skill-tag missing">+ ${s}</span>`).join("")}
        </div>
      `;
      recBox.appendChild(card);
    });
    content.appendChild(recBox);
  }

  // Sources Box (if research was performed)
  if (sources && sources.length) {
    const sourcesBox = document.createElement("div");
    sourcesBox.className = "sources-box";
    const title = document.createElement("div");
    title.className = "sources-heading";
    title.textContent = "Verified Sources";
    sourcesBox.appendChild(title);

    sources.forEach((src, idx) => {
      if (!src || !src.link) return;
      const link = document.createElement("a");
      link.href = src.link;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
      link.className = "source-item";
      link.textContent = `[${idx + 1}] ${src.title || src.link}`;
      sourcesBox.appendChild(link);
    });
    content.appendChild(sourcesBox);
  }

  row.appendChild(content);
  chatWindow.appendChild(row);

  if (sender === "bot" && scrollMode === "start" && row.offsetHeight > chatWindow.clientHeight * 0.65) {
    // Long answers: align top of the bot response cleanly inside #chat-window
    const targetTop = Math.max(0, row.offsetTop - chatWindow.offsetTop - 16);
    chatWindow.scrollTo({
      top: targetTop,
      behavior: "smooth"
    });
  } else {
    chatWindow.scrollTop = chatWindow.scrollHeight;
  }
}

// ---------- Interactive Roadmap Card Widget ----------
function createInteractiveRoadmapWidget(roadmapData) {
  const career = roadmapData.career || "Career";
  const steps = roadmapData.roadmap || [];

  const widget = document.createElement("div");
  widget.className = "roadmap-card-widget";

  // Calculate stats
  function calculateStats() {
    let completed = 0;
    steps.forEach(s => {
      if (s.status === "Completed") completed++;
    });
    const pct = steps.length ? Math.round((completed / steps.length) * 100) : 0;
    return { completed, total: steps.length, pct };
  }

  const stats = calculateStats();

  widget.innerHTML = `
    <div class="roadmap-header">
      <span class="roadmap-title">🗺️ ${career} Roadmap Progress</span>
      <span class="roadmap-stats" id="stats-pct">${stats.completed}/${stats.total} Completed (${stats.pct}%)</span>
    </div>
    <div class="roadmap-progress-bar">
      <div class="roadmap-progress-fill" id="progress-fill" style="width: ${stats.pct}%"></div>
    </div>
    <div class="roadmap-steps-list"></div>
  `;

  const stepsList = widget.querySelector(".roadmap-steps-list");
  const statsPctEl = widget.querySelector("#stats-pct");
  const progressFillEl = widget.querySelector("#progress-fill");

  steps.forEach(item => {
    const stepEl = document.createElement("div");
    stepEl.className = "roadmap-step-item";
    stepEl.innerHTML = `
      <div class="roadmap-step-top">
        <span class="step-label">Step ${item.step}: ${item.skill}</span>
        <select class="status-select" data-career="${career}" data-step="${item.step}" data-skill="${item.skill}">
          <option value="Not Started" ${item.status === "Not Started" ? "selected" : ""}>Not Started</option>
          <option value="In Progress" ${item.status === "In Progress" || item.status === "Learning" ? "selected" : ""}>In Progress</option>
          <option value="Completed" ${item.status === "Completed" || item.status === "Already known" ? "selected" : ""}>Completed</option>
        </select>
      </div>
      <div class="step-practice">💡 Practice: ${item.practice_project || "Build a project using this skill"}</div>
    `;

    const select = stepEl.querySelector(".status-select");
    select.addEventListener("change", async (e) => {
      const newStatus = e.target.value;
      item.status = newStatus;
      
      // Update visual stats immediately
      const updated = calculateStats();
      statsPctEl.textContent = `${updated.completed}/${updated.total} Completed (${updated.pct}%)`;
      progressFillEl.style.width = `${updated.pct}%`;

      // Save to PostgreSQL via API
      try {
        await authFetch("/learning-roadmap/progress", {
          method: "POST",
          body: JSON.stringify({
            career: career,
            step_index: item.step,
            skill: item.skill,
            status: newStatus
          })
        });
        statusLine.textContent = `Progress saved: Step ${item.step} (${newStatus})`;
        setTimeout(() => {
          if (statusLine.textContent.startsWith("Progress saved:")) statusLine.textContent = "";
        }, 2500);
      } catch (err) {
        console.error("Failed to save roadmap progress", err);
        statusLine.textContent = "Could not save progress to server.";
      }
    });

    stepsList.appendChild(stepEl);
  });

  return widget;
}

const historyList = document.getElementById("history-list");

// ---------- Load Sidebar Conversation List ----------
async function loadSidebarConversations() {
  if (!historyList) return;
  try {
    const res = await authFetch("/chat/conversations");
    const data = await readApiJson(res);
    const convos = Array.isArray(data.conversations) ? data.conversations : [];
    historyList.innerHTML = "";
    if (convos.length === 0) {
      historyList.innerHTML = `<div class="history-item" style="opacity:0.5">No conversations yet</div>`;
      return;
    }
    convos.forEach((c) => {
      const row = document.createElement("div");
      row.className = "history-item-row";

      const item = document.createElement("button");
      item.type = "button";
      item.className = "history-item";
      if (c.session_id === sessionId) {
        item.classList.add("active");
      }
      item.dataset.sessionId = c.session_id;
      const label = c.first_message
        ? (c.first_message.length > 36 ? c.first_message.slice(0, 36) + "…" : c.first_message)
        : "Session";
      item.textContent = label;
      item.title = c.first_message || c.session_id;
      item.addEventListener("click", () => {
        switchConversation(c.session_id);
      });

      const deleteButton = document.createElement("button");
      deleteButton.type = "button";
      deleteButton.className = "history-delete-btn";
      deleteButton.textContent = "🗑";
      deleteButton.title = "Delete conversation";
      deleteButton.setAttribute("aria-label", `Delete conversation: ${label}`);
      deleteButton.addEventListener("click", (event) => {
        event.stopPropagation();
        deleteSidebarConversation(c, row, deleteButton);
      });

      row.append(item, deleteButton);
      historyList.appendChild(row);
    });
  } catch (err) {
    if (historyList) historyList.innerHTML = `<div class="history-item" style="opacity:0.5">Current Session</div>`;
    console.warn("Could not load conversations", err);
  }
}

async function deleteSidebarConversation(conversation, row, deleteButton) {
  const label = conversation.first_message
    ? (conversation.first_message.length > 80 ? `${conversation.first_message.slice(0, 77)}…` : conversation.first_message)
    : "this conversation";
  if (sending && conversation.session_id === sessionId) {
    statusLine.textContent = "Wait for the current response to finish before deleting this conversation.";
    return;
  }
  if (!window.confirm(`Permanently delete "${label}" and all of its messages? This cannot be undone.`)) return;

  const deletingCurrent = conversation.session_id === sessionId;
  if (deletingCurrent) deletingSessionId = conversation.session_id;
  deleteButton.disabled = true;
  deleteButton.setAttribute("aria-busy", "true");
  statusLine.textContent = "Deleting conversation…";
  try {
    const url = `/chat/conversations?session_id=${encodeURIComponent(conversation.session_id)}`;
    const response = await authFetch(url, { method: "DELETE" });
    const data = await readApiJson(response);
    if (!response.ok) throw new Error(data.error || "Could not delete the conversation.");

    row.remove();
    if (deletingCurrent) {
      deletingSessionId = null;
      if (sessionId === conversation.session_id) {
        startNewChat("Conversation deleted. Started a new chat.");
      } else {
        loadSidebarConversations();
      }
    } else {
      statusLine.textContent = "Conversation deleted.";
      setTimeout(() => {
        if (statusLine.textContent === "Conversation deleted.") statusLine.textContent = "";
      }, 2500);
      loadSidebarConversations();
    }
  } catch (err) {
    if (deletingCurrent) deletingSessionId = null;
    deleteButton.disabled = false;
    deleteButton.removeAttribute("aria-busy");
    statusLine.textContent = err.message || "Could not delete the conversation. Please try again.";
  }
}

// ---------- Switch Conversation in Sidebar ----------
async function switchConversation(targetSessionId) {
  if (sending || targetSessionId === sessionId) return;
  sessionId = targetSessionId;
  sessionStorage.setItem("carrevo_session", sessionId);

  document.querySelectorAll(".history-item").forEach((el) => {
    if (el.dataset.sessionId === targetSessionId) {
      el.classList.add("active");
    } else {
      el.classList.remove("active");
    }
  });

  if (window.innerWidth <= 768 && sidebar && sidebarBackdrop) {
    sidebar.classList.remove("open");
    sidebarBackdrop.classList.remove("active");
  }

  chatWindow.innerHTML = "";
  await loadHistory(targetSessionId);
}

// ---------- Load Past Chat History ----------
async function loadHistory(filterSessionId = null) {
  statusLine.textContent = "Loading chat history...";
  try {
    const url = filterSessionId
      ? `/chat/history?session_id=${encodeURIComponent(filterSessionId)}`
      : "/chat/history";
    const res = await authFetch(url);
    const data = await readApiJson(res);
    if (!res.ok) {
      statusLine.textContent = "";
      return;
    }
    const messages = Array.isArray(data.messages) ? data.messages : [];
    if (messages.length > 0) {
      if (welcomeScreen) welcomeScreen.style.display = "none";
      messages.forEach((msg) => {
        if (typeof msg.message_text === "string" && ["user", "bot"].includes(msg.sender)) {
          addMessage(msg.message_text, msg.sender, { sources: msg.sources });
        }
      });
    } else {
      if (welcomeScreen) {
        chatWindow.appendChild(welcomeScreen);
        welcomeScreen.style.display = "block";
      }
    }
    statusLine.textContent = "";
  } catch (err) {
    statusLine.textContent = "";
    console.warn("Could not load past history", err);
  }
}

// On startup: load past history for current session if any, otherwise all
loadHistory(sessionId);
loadSidebarConversations();

// ---------- Thinking Indicator Helpers ----------
function showThinkingIndicator(label = "Carrevo is thinking...") {
  removeThinkingIndicator();
  if (welcomeScreen) welcomeScreen.style.display = "none";

  const row = document.createElement("div");
  row.className = "msg-row bot thinking-row";
  row.id = "carrevo-thinking-row";
  row.innerHTML = `
    <div class="msg-avatar">C</div>
    <div class="msg-content">
      <div class="bubble thinking-bubble">
        <div class="typing-dots"><span></span><span></span><span></span></div>
        <span>${label}</span>
      </div>
    </div>
  `;
  chatWindow.appendChild(row);
  chatWindow.scrollTop = chatWindow.scrollHeight;
}

function removeThinkingIndicator() {
  const existing = document.getElementById("carrevo-thinking-row");
  if (existing) existing.remove();
}

// ---------- Send Message ----------
async function sendMessage(text) {
  const clean = typeof text === "string" ? text.trim() : "";
  if (!clean || sending) return;
  if (deletingSessionId === sessionId) {
    statusLine.textContent = "This conversation is being deleted. Please wait.";
    return;
  }

  cancelAutoSendVoiceTimer();
  sending = true;
  sendBtn.disabled = true;
  textInput.disabled = true;
  addMessage(clean, "user");
  textInput.value = "";
  statusLine.textContent = "Carrevo is thinking...";
  showThinkingIndicator("Carrevo is thinking...");

  try {
    const res = await authFetch("/chat", {
      method: "POST",
      body: JSON.stringify({ message: clean, session_id: sessionId })
    });
    const data = await readApiJson(res);
    removeThinkingIndicator();

    if (!res.ok) {
      addMessage(data.error || "An error occurred while processing your request.", "bot");
      return;
    }

    const replyText = typeof data.reply === "string" ? data.reply : "Here is your guidance:";
    const sources = data.research && Array.isArray(data.research.sources) ? data.research.sources : null;
    const recommendations = Array.isArray(data.recommendations) ? data.recommendations : null;

    let roadmapData = null;
    if (data.roadmap && Array.isArray(data.roadmap) && data.roadmap.length) {
      roadmapData = {
        career: data.career || "Career",
        roadmap: data.roadmap
      };
    } else if (data.intent === "learning_roadmap" && data.roadmap) {
      roadmapData = data;
    }

    const searchProvider = data.research && data.research.provider;
    const providerLabel = String(data.model_used || "").startsWith("gemini-")
      ? "Gemini AI"
      : "Groq AI";
    const modeLabel = (data.search_used || (sources && sources.length))
      ? (searchProvider === "gemini_google_search"
        ? "Gemini + Google Search"
        : searchProvider === "groq_browser_search" ? "Groq Web Search" : "Web Search")
      : (data.mode === "ai" ? providerLabel : "Local");

    addMessage(replyText, "bot", {
      sources: sources,
      recommendations: recommendations,
      roadmapData: roadmapData,
      modeLabel: modeLabel,
      scrollMode: "start"
    });

    if (data.fallback_used && data.fallback_reason) {
      statusLine.textContent = data.fallback_reason;
      setTimeout(() => {
        if (statusLine.textContent === data.fallback_reason) statusLine.textContent = "";
      }, 4000);
    }

    if (voiceOutputEnabled) {
      speak(replyText, null, false);
    }
    loadSidebarConversations();
  } catch (err) {
    removeThinkingIndicator();
    addMessage(err.message || "Couldn't reach Carrevo backend. Please verify that Flask is running.", "bot");
  } finally {
    removeThinkingIndicator();
    sending = false;
    sendBtn.disabled = false;
    textInput.disabled = false;
    if (statusLine.textContent === "Carrevo is thinking...") statusLine.textContent = "";
    textInput.focus();
  }
}

// Form submission
form.addEventListener("submit", (e) => {
  e.preventDefault();
  cancelAutoSendVoiceTimer();
  sendMessage(textInput.value);
});

// Chips click handler (supports regular prompts; quiz triggers handled cleanly by quiz.js)
document.querySelectorAll(".chip-btn").forEach((chip) => {
  chip.addEventListener("click", () => {
    if (chip.id === "chip-quiz-btn" || chip.dataset.action === "quiz") {
      return;
    }
    if (chip.dataset.msg) {
      sendMessage(chip.dataset.msg);
    }
  });
});

// Welcome screen prompt cards click handler
document.querySelectorAll(".prompt-card").forEach((card) => {
  card.addEventListener("click", () => {
    sendMessage(card.dataset.prompt);
  });
});

// Sidebar tool buttons click handler
document.querySelectorAll(".tool-item").forEach((item) => {
  item.addEventListener("click", () => {
    if (window.innerWidth <= 768 && sidebar && sidebarBackdrop) {
      sidebar.classList.remove("open");
      sidebarBackdrop.classList.remove("active");
    }
    sendMessage(item.dataset.prompt);
  });
});

// ---------- Voice Input: MediaRecorder + Groq Whisper (with Safe Fallback) ----------
const SILENCE_TIMEOUT_MS = 2500;
const INITIAL_NO_SPEECH_MS = 12000;
const MAX_RECORDING_MS = 90000;
const MIN_RECORDING_BEFORE_SILENCE_MS = 900;
const MIN_AUDIO_BYTES = 600;
const AUTO_SEND_DELAY_MS = 1600;

let isRecording = false;
let isTranscribing = false;
let voiceSubmitted = false;
let autoSendDelayTimer = null;

// MediaRecorder state
let mediaRecorder = null;
let mediaStream = null;
let audioChunks = [];
let audioContext = null;
let analyserNode = null;
let silenceMonitorTimer = null;
let maxRecordingTimer = null;
let recordingStartTime = 0;
let lastSpeechTime = 0;
let hasSpokenInClip = false;
let recordingStopReason = "manual";
let selectedMimeType = "";

// Fallback Browser Web Speech API state
const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
let recognition = null;
let recognizing = false;
let finalTranscript = "";
let speechDetected = false;
let browserSilenceTimer = null;

function cancelAutoSendVoiceTimer() {
  if (autoSendDelayTimer) {
    clearTimeout(autoSendDelayTimer);
    autoSendDelayTimer = null;
  }
}

// Cancel auto-send cleanly if the user edits or clicks inside the input box to review
textInput.addEventListener("pointerdown", () => {
  if (autoSendDelayTimer) {
    cancelAutoSendVoiceTimer();
    statusLine.textContent = "Reviewing transcript — edit if needed and press Enter to send.";
  }
});

textInput.addEventListener("input", () => {
  if (autoSendDelayTimer) {
    cancelAutoSendVoiceTimer();
    statusLine.textContent = "Editing transcript — press Enter or Send when ready.";
  }
});

textInput.addEventListener("keydown", (e) => {
  if (e.key === "Escape" && autoSendDelayTimer) {
    cancelAutoSendVoiceTimer();
    statusLine.textContent = "Auto-send cancelled. Edit your question or press Enter to send.";
  }
});

function formatDurationSeconds(ms) {
  const sec = Math.max(0, Math.floor(ms / 1000));
  const m = Math.floor(sec / 60);
  const s = sec % 60;
  return `${m}:${String(s).padStart(2, "0")}`;
}

function getSupportedRecordingMimeType() {
  if (typeof MediaRecorder === "undefined" || typeof MediaRecorder.isTypeSupported !== "function") {
    return "";
  }
  const candidates = [
    "audio/webm;codecs=opus",
    "audio/webm",
    "audio/ogg;codecs=opus",
    "audio/mp4",
    "audio/wav"
  ];
  for (const mime of candidates) {
    if (MediaRecorder.isTypeSupported(mime)) return mime;
  }
  return "";
}

function mimeToFilename(mime) {
  const base = (mime || "audio/webm").split(";")[0].trim().toLowerCase();
  const extMap = {
    "audio/webm": "recording.webm",
    "video/webm": "recording.webm",
    "audio/ogg": "recording.ogg",
    "audio/mp4": "recording.m4a",
    "audio/wav": "recording.wav",
    "audio/mpeg": "recording.mp3"
  };
  return extMap[base] || "recording.webm";
}

function correctTechnicalVocabulary(text) {
  if (!text || typeof text !== "string") return "";
  let s = text;

  // Safe spacing and casing normalization only; never alter unrelated spoken words
  s = s.replace(/\b(?:post\s*gres?\s*sql|post\s*gre\s*sql|postgres\s+sql)\b/gi, "PostgreSQL");
  s = s.replace(/\bjava\s+scripts?\b/gi, "JavaScript");
  s = s.replace(/\btype\s+scripts?\b/gi, "TypeScript");
  s = s.replace(/\breact\s+js\b|\breactjs\b/gi, "React");
  s = s.replace(/\bnode\s+js\b|\bnode\s+dot\s+js\b/gi, "Node.js");
  s = s.replace(/\bfast\s+a\s+p\s+i\b|\bfastapi\b/gi, "FastAPI");
  s = s.replace(/\brest\s+a\s+p\s+i\b/gi, "REST API");
  s = s.replace(/\ba\s+p\s+is\b/gi, "APIs");
  s = s.replace(/\ba\s+p\s+i\b/gi, "API");
  s = s.replace(/\bh\s+t\s+m\s+l\b/gi, "HTML");
  s = s.replace(/\bc\s+s\s+s\b/gi, "CSS");
  s = s.replace(/\bd\s+jango\b/gi, "Django");
  s = s.replace(/\bdata\s+bases?\b/gi, "database");
  s = s.replace(/\broad\s+maps?\b/gi, "roadmap");
  s = s.replace(/\bfull[- ]stack\b/gi, "full stack");

  s = s.replace(
    /\bback[- ]end(?=\s+(?:developer|development|engineer|engineering|roadmap|web|api|code|server|skills?|framework|stack|interview|questions?)\b)/gi,
    "backend"
  );
  s = s.replace(
    /(?<=\b(?:python|flask|django|node\.js|fastapi|server|api|frontend)\s+(?:and\s+)?)back[- ]end\b/gi,
    "backend"
  );

  s = s.replace(
    /\bfront[- ]end(?=\s+(?:developer|development|engineer|engineering|roadmap|web|ui|ux|skills?|framework|stack|interview|questions?)\b)/gi,
    "frontend"
  );
  s = s.replace(
    /(?<=\b(?:html|css|javascript|react|backend)\s+(?:and\s+)?)front[- ]end\b/gi,
    "frontend"
  );

  s = s.replace(/\bpython\b/gi, "Python");
  s = s.replace(/\bflask\b/gi, "Flask");
  s = s.replace(/\bdjango\b/gi, "Django");
  s = s.replace(/\bpostgresql\b/gi, "PostgreSQL");
  s = s.replace(/\bjavascript\b/gi, "JavaScript");

  return s.replace(/\s+/g, " ").trim();
}

function setMicUiState(recordingActive, transcribingActive = false) {
  micBtn.classList.toggle("recording", recordingActive);
  micBtn.disabled = transcribingActive;
  if (recordingActive) {
    micBtn.setAttribute("aria-label", "Stop voice recording");
    micBtn.title = "Stop recording";
  } else if (transcribingActive) {
    micBtn.setAttribute("aria-label", "Transcribing voice input");
    micBtn.title = "Transcribing...";
  } else {
    micBtn.setAttribute("aria-label", "Start voice input");
    micBtn.title = "Speak to Carrevo";
  }
}

function releaseMediaRecorderResources() {
  if (silenceMonitorTimer) {
    clearInterval(silenceMonitorTimer);
    silenceMonitorTimer = null;
  }
  if (maxRecordingTimer) {
    clearTimeout(maxRecordingTimer);
    maxRecordingTimer = null;
  }
  if (audioContext) {
    try { audioContext.close(); } catch (_) {}
    audioContext = null;
    analyserNode = null;
  }
  if (mediaStream) {
    mediaStream.getTracks().forEach((track) => {
      try { track.stop(); } catch (_) {}
    });
    mediaStream = null;
  }
}

function cleanupVoiceResources() {
  cancelAutoSendVoiceTimer();
  clearBrowserSilenceTimer();
  recordingStopReason = "aborted";
  if (mediaRecorder && mediaRecorder.state === "recording") {
    try { mediaRecorder.stop(); } catch (_) {}
  }
  releaseMediaRecorderResources();
  isRecording = false;
  if (recognizing && recognition) {
    try { recognition.abort(); } catch (_) {}
  }
  recognizing = false;
  setMicUiState(false, false);
}

window.addEventListener("beforeunload", () => {
  cleanupVoiceResources();
  stopSpeaking();
});

function presentTranscriptAndMaybeSend(transcript) {
  const clean = (transcript || "").trim();
  if (!clean) {
    statusLine.textContent = "No clear speech detected. Try again or type your question.";
    setTimeout(() => {
      if (statusLine.textContent.startsWith("No clear speech")) statusLine.textContent = "";
    }, 3500);
    return;
  }

  textInput.value = clean;
  textInput.focus();
  textInput.setSelectionRange(clean.length, clean.length);

  if (autoSendVoice && !sending && !voiceSubmitted) {
    cancelAutoSendVoiceTimer();
    statusLine.textContent = `✅ Ready: "${clean.slice(-48)}" — sending shortly (type or Esc to edit)`;
    autoSendDelayTimer = setTimeout(() => {
      autoSendDelayTimer = null;
      const latestText = (textInput.value || "").trim();
      if (latestText && !voiceSubmitted && !sending) {
        voiceSubmitted = true;
        sendMessage(latestText);
      }
    }, AUTO_SEND_DELAY_MS);
  } else {
    statusLine.textContent = "✅ Transcribed! Review or edit your question, then press Enter to send.";
  }
}

async function startGroqVoiceRecording() {
  if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia || typeof MediaRecorder === "undefined") {
    return false;
  }

  stopSpeaking();
  cancelAutoSendVoiceTimer();
  voiceSubmitted = false;
  audioChunks = [];
  hasSpokenInClip = false;
  recordingStopReason = "manual";

  try {
    mediaStream = await navigator.mediaDevices.getUserMedia({
      audio: {
        echoCancellation: true,
        noiseSuppression: true,
        autoGainControl: true
      }
    });
  } catch (err) {
    if (err && (err.name === "NotAllowedError" || err.name === "PermissionDeniedError")) {
      statusLine.textContent = "❌ Microphone access denied. Please allow microphone permissions or type your question.";
    } else if (err && err.name === "NotFoundError") {
      statusLine.textContent = "❌ No microphone found on this device. Please type your question.";
    } else {
      statusLine.textContent = "❌ Could not access microphone. Please check audio settings.";
    }
    return true; // handled
  }

  selectedMimeType = getSupportedRecordingMimeType();
  try {
    mediaRecorder = selectedMimeType
      ? new MediaRecorder(mediaStream, { mimeType: selectedMimeType })
      : new MediaRecorder(mediaStream);
  } catch (_err) {
    mediaRecorder = new MediaRecorder(mediaStream);
    selectedMimeType = mediaRecorder.mimeType || "audio/webm";
  }

  mediaRecorder.ondataavailable = (e) => {
    if (e.data && e.data.size > 0) {
      audioChunks.push(e.data);
    }
  };

  mediaRecorder.onstop = async () => {
    const reason = recordingStopReason;
    const durationMs = Date.now() - recordingStartTime;
    const mimeUsed = (mediaRecorder && mediaRecorder.mimeType) || selectedMimeType || "audio/webm";
    const recordedChunks = audioChunks.slice();
    audioChunks = [];
    isRecording = false;
    releaseMediaRecorderResources();

    if (reason === "aborted") {
      setMicUiState(false, false);
      return;
    }

    const blob = new Blob(recordedChunks, { type: mimeUsed });
    if (reason === "no-speech" || blob.size < MIN_AUDIO_BYTES) {
      setMicUiState(false, false);
      statusLine.textContent = "No speech detected. Speak clearly after clicking the mic, or type your question.";
      setTimeout(() => {
        if (statusLine.textContent.startsWith("No speech detected")) statusLine.textContent = "";
      }, 3500);
      return;
    }

    isTranscribing = true;
    setMicUiState(false, true);
    statusLine.textContent = "⏳ Transcribing speech with Groq Whisper...";

    try {
      const formData = new FormData();
      formData.append("audio", blob, mimeToFilename(mimeUsed));
      formData.append("duration_ms", String(durationMs));

      const res = await authFetch("/speech/transcribe", {
        method: "POST",
        body: formData,
        timeoutMs: 30000
      });
      const data = await readApiJson(res);

      if (res.status === 503 && data.stt_configured === false) {
        speechSttEnabled = false;
        statusLine.textContent = data.error || "Groq voice transcription is not configured. Using text or browser voice.";
        return;
      }

      if (!res.ok) {
        statusLine.textContent = data.error || "Could not transcribe audio. Please try again or type your message.";
        return;
      }

      if (data.empty_speech || !data.text) {
        presentTranscriptAndMaybeSend("");
        return;
      }

      presentTranscriptAndMaybeSend(data.text);
    } catch (err) {
      statusLine.textContent = err.message || "Network error during transcription. Please try again or type.";
    } finally {
      isTranscribing = false;
      setMicUiState(false, false);
    }
  };

  recordingStartTime = Date.now();
  lastSpeechTime = recordingStartTime;
  isRecording = true;
  setMicUiState(true, false);
  statusLine.textContent = "🎙️ Recording 0:00 — speak naturally (click mic to stop)";

  // Monitor audio amplitude for automatic silence detection
  try {
    const AudioCtx = window.AudioContext || window.webkitAudioContext;
    if (AudioCtx) {
      audioContext = new AudioCtx();
      const source = audioContext.createMediaStreamSource(mediaStream);
      analyserNode = audioContext.createAnalyser();
      analyserNode.fftSize = 1024;
      source.connect(analyserNode);
      const buffer = new Float32Array(analyserNode.fftSize);

      silenceMonitorTimer = setInterval(() => {
        if (!isRecording || !analyserNode) return;
        analyserNode.getFloatTimeDomainData(buffer);
        let sumSq = 0;
        for (let i = 0; i < buffer.length; i++) {
          sumSq += buffer[i] * buffer[i];
        }
        const rms = Math.sqrt(sumSq / buffer.length);
        const now = Date.now();
        const elapsed = now - recordingStartTime;

        if (rms > 0.018) {
          hasSpokenInClip = true;
          lastSpeechTime = now;
        }

        statusLine.textContent = `🎙️ Recording ${formatDurationSeconds(elapsed)} — ${hasSpokenInClip ? "listening (auto-stops after pause)" : "speak now (click mic to stop)"}`;

        if (hasSpokenInClip && elapsed >= MIN_RECORDING_BEFORE_SILENCE_MS && (now - lastSpeechTime) >= SILENCE_TIMEOUT_MS) {
          stopGroqVoiceRecording("silence");
        } else if (!hasSpokenInClip && elapsed >= INITIAL_NO_SPEECH_MS) {
          stopGroqVoiceRecording("no-speech");
        }
      }, 140);
    }
  } catch (_) {
    // AudioContext optional; manual stop remains active
  }

  maxRecordingTimer = setTimeout(() => {
    if (isRecording) stopGroqVoiceRecording("max-duration");
  }, MAX_RECORDING_MS);

  mediaRecorder.start();
  return true;
}

function stopGroqVoiceRecording(reason = "manual") {
  recordingStopReason = reason;
  if (mediaRecorder && mediaRecorder.state === "recording") {
    statusLine.textContent = "⏳ Finishing recording...";
    try {
      mediaRecorder.stop();
    } catch (_) {
      releaseMediaRecorderResources();
      isRecording = false;
      setMicUiState(false, false);
    }
  } else {
    releaseMediaRecorderResources();
    isRecording = false;
    setMicUiState(false, false);
  }
}

// ---------- Fallback Browser Web Speech API (when Groq STT not configured) ----------
function clearBrowserSilenceTimer() {
  if (browserSilenceTimer) {
    clearTimeout(browserSilenceTimer);
    browserSilenceTimer = null;
  }
}

function chooseBestTranscript(result) {
  const technicalTerms = [
    "python", "flask", "backend", "frontend", "developer",
    "programming", "javascript", "database", "postgresql",
    "html", "css", "react", "django", "api", "roadmap"
  ];
  let bestText = result[0].transcript;
  let bestScore = -1;
  for (let j = 0; j < result.length; j++) {
    const candidate = result[j].transcript;
    const lower = candidate.toLowerCase();
    let score = result[j].confidence || 0;
    for (const term of technicalTerms) {
      if (lower.includes(term)) score += 0.5;
    }
    if (score > bestScore) {
      bestScore = score;
      bestText = candidate;
    }
  }
  return bestText;
}

function finishBrowserSpeechRecognition() {
  clearBrowserSilenceTimer();
  const captured = correctTechnicalVocabulary((finalTranscript || textInput.value || "").trim());
  if (recognizing && recognition) {
    try { recognition.stop(); } catch (_) {}
  }
  if (captured) {
    presentTranscriptAndMaybeSend(captured);
  } else {
    statusLine.textContent = "";
  }
}

function resetBrowserSilenceTimer() {
  clearBrowserSilenceTimer();
  if (recognizing && speechDetected && !voiceSubmitted) {
    browserSilenceTimer = setTimeout(() => {
      finishBrowserSpeechRecognition();
    }, SILENCE_TIMEOUT_MS);
  }
}

if (SpeechRecognition) {
  recognition = new SpeechRecognition();
  recognition.lang = "en-IN";
  recognition.continuous = true;
  recognition.interimResults = true;
  recognition.maxAlternatives = 3;

  recognition.onstart = () => {
    recognizing = true;
    finalTranscript = "";
    speechDetected = false;
    voiceSubmitted = false;
    clearBrowserSilenceTimer();
    setMicUiState(true, false);
    statusLine.textContent = "🎙️ Listening (browser speech)... click mic to stop";
  };

  recognition.onresult = (event) => {
    let interim = "";
    for (let i = event.resultIndex; i < event.results.length; i++) {
      const result = event.results[i];
      const chosen = chooseBestTranscript(result);
      if (result.isFinal) {
        finalTranscript = correctTechnicalVocabulary(finalTranscript + " " + chosen) + " ";
      } else {
        interim += chosen;
      }
    }

    const currentText = correctTechnicalVocabulary((finalTranscript + interim).trim());
    if (currentText) {
      speechDetected = true;
      textInput.value = currentText;
      statusLine.textContent = `🎙️ "${currentText.slice(-55)}"`;
      resetBrowserSilenceTimer();
    }
  };

  recognition.onerror = (event) => {
    if (event.error === "no-speech") {
      if (!speechDetected) {
        statusLine.textContent = "🎙️ Still listening... speak when ready";
      }
      return;
    }
    clearBrowserSilenceTimer();
    if (event.error === "not-allowed") {
      statusLine.textContent = "❌ Microphone access denied. Enable permissions or type your question.";
    } else if (event.error !== "aborted") {
      statusLine.textContent = `Voice input status: ${event.error}`;
    }
    recognizing = false;
    setMicUiState(false, false);
  };

  recognition.onend = () => {
    recognizing = false;
    setMicUiState(false, false);
    clearBrowserSilenceTimer();

    const captured = correctTechnicalVocabulary((finalTranscript || textInput.value || "").trim());
    if (captured && !autoSendDelayTimer && !voiceSubmitted && !sending) {
      presentTranscriptAndMaybeSend(captured);
    } else if (!captured && statusLine.textContent.startsWith("🎙️")) {
      statusLine.textContent = "";
    }
  };
}

micBtn.addEventListener("click", async () => {
  if (sending || isTranscribing) {
    statusLine.textContent = isTranscribing ? "⏳ Transcribing previous recording..." : "Carrevo is currently responding...";
    return;
  }

  // Active recording -> manual stop
  if (isRecording) {
    stopGroqVoiceRecording("manual");
    return;
  }
  if (recognizing && recognition) {
    finishBrowserSpeechRecognition();
    return;
  }

  // Prefer Groq Whisper via MediaRecorder when configured & supported
  if (speechSttEnabled && navigator.mediaDevices && navigator.mediaDevices.getUserMedia && typeof MediaRecorder !== "undefined") {
    const handled = await startGroqVoiceRecording();
    if (handled) return;
  }

  // Fallback to Browser SpeechRecognition when Groq STT is unconfigured
  if (recognition) {
    try {
      stopSpeaking();
      cancelAutoSendVoiceTimer();
      finalTranscript = "";
      speechDetected = false;
      voiceSubmitted = false;
      clearBrowserSilenceTimer();
      recognition.start();
    } catch (_err) {
      statusLine.textContent = "Microphone couldn't start. Check browser permissions or type your question.";
    }
    return;
  }

  statusLine.textContent = "Voice recording requires microphone permission & supported browser (or Groq Whisper).";
});

// ---------- Web Speech API: Text-to-Speech (Full Answer Playback + Controls) ----------
let activeResumeTimer = null;
let ttsActive = false;
let ttsPaused = false;
let activeSpeakButton = null;
let preferredVoice = null;
let ttsPlaybackId = 0;

function pickPreferredVoice() {
  if (!("speechSynthesis" in window)) return null;
  const voices = window.speechSynthesis.getVoices() || [];
  if (!voices.length) return null;
  return (
    voices.find((v) => v.lang && v.lang.toLowerCase() === "en-in") ||
    voices.find((v) => v.lang && v.lang.toLowerCase().startsWith("en-gb")) ||
    voices.find((v) => v.lang && v.lang.toLowerCase().startsWith("en-us")) ||
    voices.find((v) => v.lang && v.lang.toLowerCase().startsWith("en")) ||
    null
  );
}

if ("speechSynthesis" in window) {
  preferredVoice = pickPreferredVoice();
  window.speechSynthesis.onvoiceschanged = () => {
    preferredVoice = pickPreferredVoice();
  };
}

function updateTtsUi(isActive, isPaused = false, btn = null) {
  ttsActive = isActive;
  ttsPaused = isPaused;
  if (activeSpeakButton && activeSpeakButton !== btn) {
    activeSpeakButton.textContent = "🔊 Listen";
  }
  activeSpeakButton = isActive ? btn : null;
  if (activeSpeakButton) {
    activeSpeakButton.textContent = "⏹️ Stop";
  }
  if (ttsControls) {
    ttsControls.classList.toggle("hidden", !isActive);
  }
  if (ttsPauseBtn) {
    ttsPauseBtn.textContent = isPaused ? "▶️ Resume" : "⏸️ Pause";
  }
}

function stopSpeaking() {
  ttsPlaybackId++;
  if ("speechSynthesis" in window) {
    window.speechSynthesis.cancel();
  }
  if (activeResumeTimer) {
    clearInterval(activeResumeTimer);
    activeResumeTimer = null;
  }
  updateTtsUi(false, false, null);
}

function splitSpeechChunks(plainText, maxLen = 185) {
  const rawSentences = plainText.match(/[^.!?]+[.!?]*/g) || [plainText];
  const chunks = [];

  for (const sentence of rawSentences) {
    const clean = sentence.trim();
    if (!clean) continue;
    if (clean.length <= maxLen) {
      chunks.push(clean);
      continue;
    }

    // Break long sentences at commas/semicolons/spaces so SpeechSynthesis never stalls
    let remaining = clean;
    while (remaining.length > maxLen) {
      let splitAt = -1;
      for (const sep of [", ", "; ", ": ", " - ", " "]) {
        const idx = remaining.lastIndexOf(sep, maxLen);
        if (idx > 40) {
          splitAt = idx + sep.length;
          break;
        }
      }
      if (splitAt <= 0) splitAt = maxLen;
      chunks.push(remaining.slice(0, splitAt).trim());
      remaining = remaining.slice(splitAt).trim();
    }
    if (remaining) chunks.push(remaining);
  }
  return chunks;
}

function speak(text, triggerBtn = null, forcePlay = false) {
  if (!("speechSynthesis" in window) || typeof SpeechSynthesisUtterance !== "function") return;
  if (!voiceOutputEnabled && !forcePlay) return;

  stopSpeaking();
  const currentRunId = ++ttsPlaybackId;

  const plainText = String(text || "")
    .replace(/```[\s\S]*?```/g, " Code example omitted. ")
    .replace(/`([^`]+)`/g, "$1")
    .replace(/\[([^\]]+)\]\((https?:\/\/[^\s)]+)\)/g, "$1")
    .replace(/#{1,6}\s+/g, "")
    .replace(/[*_~>[\]()]/g, " ")
    .replace(/\s+/g, " ")
    .trim();

  if (!plainText) return;

  const chunks = splitSpeechChunks(plainText, 185);
  if (!chunks.length) return;

  let currentChunkIdx = 0;
  if (!preferredVoice) preferredVoice = pickPreferredVoice();

  updateTtsUi(true, false, triggerBtn);

  // Chrome TTS workaround: keep active speech alive past 15s cutoff without breaking user pause
  activeResumeTimer = setInterval(() => {
    if (currentRunId !== ttsPlaybackId) {
      clearInterval(activeResumeTimer);
      activeResumeTimer = null;
      return;
    }
    if (window.speechSynthesis.speaking && !ttsPaused) {
      window.speechSynthesis.pause();
      window.speechSynthesis.resume();
    }
  }, 10000);

  function speakNextChunk() {
    if (currentRunId !== ttsPlaybackId || currentChunkIdx >= chunks.length || (!voiceOutputEnabled && !forcePlay)) {
      if (currentRunId === ttsPlaybackId) {
        stopSpeaking();
      }
      return;
    }

    const chunk = chunks[currentChunkIdx++].trim();
    if (!chunk) {
      speakNextChunk();
      return;
    }

    const utterance = new SpeechSynthesisUtterance(chunk);
    if (preferredVoice) {
      utterance.voice = preferredVoice;
      utterance.lang = preferredVoice.lang;
    } else {
      utterance.lang = "en-IN";
    }
    utterance.rate = 1.0;

    utterance.onend = () => {
      if (currentRunId === ttsPlaybackId) {
        speakNextChunk();
      }
    };
    utterance.onerror = () => {
      if (currentRunId === ttsPlaybackId) {
        stopSpeaking();
      }
    };

    window.speechSynthesis.speak(utterance);
  }

  speakNextChunk();
}

if (ttsPauseBtn) {
  ttsPauseBtn.addEventListener("click", () => {
    if (!("speechSynthesis" in window) || !ttsActive) return;
    if (ttsPaused) {
      window.speechSynthesis.resume();
      updateTtsUi(true, false, activeSpeakButton);
    } else {
      window.speechSynthesis.pause();
      updateTtsUi(true, true, activeSpeakButton);
    }
  });
}

if (ttsStopBtn) {
  ttsStopBtn.addEventListener("click", () => {
    stopSpeaking();
  });
}

if (!("speechSynthesis" in window)) {
  voiceOutputEnabled = false;
  voiceToggle.disabled = true;
  voiceToggle.title = "Spoken replies not supported in this browser.";
  voiceToggle.classList.add("muted");
  voiceLabel.textContent = "Voice N/A";
}

voiceToggle.addEventListener("click", () => {
  voiceOutputEnabled = !voiceOutputEnabled;
  voiceToggle.setAttribute("aria-pressed", String(voiceOutputEnabled));
  voiceIcon.textContent = voiceOutputEnabled ? "🔊" : "🔇";
  voiceLabel.textContent = voiceOutputEnabled ? "Voice On" : "Voice Off";
  voiceToggle.classList.toggle("muted", !voiceOutputEnabled);
  if (!voiceOutputEnabled) {
    stopSpeaking();
  }
});
