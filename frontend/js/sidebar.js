(function () {
  const aside = document.getElementById("sidebar");
  if (!aside) return;

  const currentPage = document.body.dataset.page || "chat";
  const items = [
    { page: "chat", label: "Chat", href: "index.html", icon: "💬" },
    { page: "roadmaps", label: "Learning Roadmaps", href: "roadmaps.html", icon: "🗺️" },
    { page: "resume", label: "Resume & Interview", href: "resume.html", icon: "📝" },
    { page: "courses", label: "Course Knowledge", href: "courses.html", icon: "💡" },
    { page: "quiz", label: "Skills & Knowledge Quiz", href: "quiz.html", icon: "🧠" },
  ];

  const nav = items.map((item) => {
    const active = item.page === currentPage;
    return `<a class="tool-item${active ? " active" : ""}" href="${item.href}"${active ? ' aria-current="page"' : ""}>
      <span aria-hidden="true">${item.icon}</span><span>${item.label}</span>
    </a>`;
  }).join("");

  const chatAction = currentPage === "chat"
    ? `<button type="button" class="new-chat-btn" id="new-chat-btn">
        <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
          <line x1="12" y1="5" x2="12" y2="19"></line><line x1="5" y1="12" x2="19" y2="12"></line>
        </svg><span>New Chat</span>
      </button>`
    : `<a class="new-chat-btn" href="index.html">Open Chat</a>`;

  aside.innerHTML = `
    <div class="sidebar-header">
      <a class="sidebar-brand" href="index.html"><span class="brand-dot"></span><h2>Carrevo</h2></a>
      <span class="mode-badge" id="app-mode-badge">Loading</span>
    </div>
    <div class="sidebar-actions">${chatAction}</div>
    <nav class="sidebar-nav" aria-label="Carrevo pages">
      <div class="nav-section">
        <div class="nav-section-title">Workspace</div>
        <div class="quick-tools-list">${nav}</div>
      </div>
      ${currentPage === "chat" ? `
        <div class="nav-section">
          <div class="nav-section-title">Recent Conversations</div>
          <div class="history-list" id="history-list"><div class="history-item history-loading">Loading...</div></div>
        </div>` : ""}
    </nav>
    <div class="sidebar-user">
      <div class="user-profile">
        <div class="user-avatar" id="user-avatar">U</div>
        <span class="user-name" id="username-label">Learner</span>
      </div>
      <button type="button" class="btn-logout" id="logout-btn" title="Log out">Log out</button>
    </div>`;
})();
