requireAuth();

const pageUser = getUser();
const pageUserName = document.getElementById("username-label");
const pageUserAvatar = document.getElementById("user-avatar");
if (pageUser) {
  if (pageUserName) pageUserName.textContent = pageUser.username || "Learner";
  if (pageUserAvatar) pageUserAvatar.textContent = (pageUser.username || "U").charAt(0).toUpperCase();
}

const pageSidebar = document.getElementById("sidebar");
const pageBackdrop = document.getElementById("sidebar-backdrop");
const pageMenuToggle = document.getElementById("menu-toggle");
if (pageMenuToggle && pageSidebar && pageBackdrop) {
  pageMenuToggle.addEventListener("click", () => {
    pageSidebar.classList.toggle("open");
    pageBackdrop.classList.toggle("active");
  });
  pageBackdrop.addEventListener("click", () => {
    pageSidebar.classList.remove("open");
    pageBackdrop.classList.remove("active");
  });
  pageSidebar.querySelectorAll("a[href]").forEach((link) => {
    link.addEventListener("click", () => {
      pageSidebar.classList.remove("open");
      pageBackdrop.classList.remove("active");
    });
  });
}

const pageLogout = document.getElementById("logout-btn");
if (pageLogout) {
  pageLogout.addEventListener("click", async () => {
    pageLogout.disabled = true;
    try {
      await authFetch("/auth/logout", { method: "POST" });
    } catch (error) {
      console.error("Could not revoke session on server", error);
    } finally {
      clearSession();
      window.location.href = "login.html";
    }
  });
}

apiFetch("/health")
  .then(readApiJson)
  .then((data) => {
    const badge = document.getElementById("app-mode-badge");
    if (!badge) return;
    const aiStatus = data.ai_status || {};
    if (!aiStatus.is_configured) {
      badge.textContent = data.search_configured ? "Local + Web" : "Local Mode";
    } else {
      const provider = aiStatus.provider === "gemini" ? "Gemini AI" : aiStatus.provider === "groq" ? "Groq AI" : "AI Mode";
      badge.textContent = data.search_configured ? `${provider} + Web` : provider;
    }
  })
  .catch((error) => console.error("Could not load Carrevo mode", error));
