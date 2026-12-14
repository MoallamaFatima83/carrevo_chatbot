// Shared auth & API helpers for Carrevo frontend pages.
const API_BASE = (
  window.CARREVO_API_BASE ||
  (window.location.origin && window.location.origin.startsWith("http")
    ? `${window.location.origin}/api`
    : "http://localhost:5000/api")
).replace(/\/+$/, "");

let activeRefreshPromise = null;

function apiUrl(path) {
  return `${API_BASE}/${String(path).replace(/^\/+/, "")}`;
}

async function apiFetch(path, options = {}) {
  const { timeoutMs = 60000, signal, ...fetchOptions } = options;
  const headers = new Headers(fetchOptions.headers || {});
  const isFormData = typeof FormData !== "undefined" && fetchOptions.body instanceof FormData;
  if (fetchOptions.body != null && !isFormData && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }

  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), timeoutMs);
  try {
    return await fetch(apiUrl(path), {
      ...fetchOptions,
      headers,
      signal: signal || controller.signal,
    });
  } catch (error) {
    if (error.name === "AbortError") {
      throw new Error("The request timed out. Please try again.");
    }
    throw new Error("Couldn't reach Carrevo. Check that the Flask backend is running.");
  } finally {
    clearTimeout(timeoutId);
  }
}

async function readApiJson(response) {
  try {
    const data = await response.json();
    return data && typeof data === "object" ? data : {};
  } catch {
    return {};
  }
}

async function submitAuthForm(form, path, payload, actionLabel) {
  const errorMessage = document.getElementById("error-msg");
  const successMessage = document.getElementById("success-msg");
  const submitButton = form.querySelector('button[type="submit"]');
  const originalLabel = submitButton.textContent;

  if (errorMessage) errorMessage.textContent = "";
  if (successMessage) successMessage.textContent = "";
  submitButton.disabled = true;
  submitButton.innerHTML = `<span class="spinner"></span> ${actionLabel}...`;
  form.setAttribute("aria-busy", "true");

  try {
    const response = await apiFetch(path, {
      method: "POST",
      body: JSON.stringify(payload),
    });
    const data = await readApiJson(response);
    if (!response.ok) {
      throw new Error(data.error || `${actionLabel} failed. Please verify your details.`);
    }
    if (!data.token || !data.user) {
      throw new Error("The server returned an invalid session. Please try again.");
    }

    setSession(data.token, data.user, data.refresh_token || null);
    if (successMessage) {
      successMessage.textContent = "Success! Redirecting to Carrevo...";
    }
    setTimeout(() => {
      window.location.href = "index.html";
    }, 400);
  } catch (error) {
    if (errorMessage) {
      errorMessage.textContent = error.message || `${actionLabel} failed. Please try again.`;
    }
  } finally {
    submitButton.disabled = false;
    submitButton.textContent = originalLabel;
    form.removeAttribute("aria-busy");
  }
}

function getToken() {
  return localStorage.getItem("carrevo_token");
}

function getRefreshToken() {
  return localStorage.getItem("carrevo_refresh_token");
}

function getUser() {
  const raw = localStorage.getItem("carrevo_user");
  if (!raw) return null;
  try {
    return JSON.parse(raw);
  } catch {
    localStorage.removeItem("carrevo_user");
    return null;
  }
}

function setSession(token, user, refreshToken = null) {
  localStorage.setItem("carrevo_token", token);
  localStorage.setItem("carrevo_user", JSON.stringify(user));
  if (refreshToken) {
    localStorage.setItem("carrevo_refresh_token", refreshToken);
  }
}

function clearSession() {
  localStorage.removeItem("carrevo_token");
  localStorage.removeItem("carrevo_refresh_token");
  localStorage.removeItem("carrevo_user");
  sessionStorage.removeItem("carrevo_session");
}

function parseJwtExp(token) {
  if (!token || typeof token !== "string") return null;
  const parts = token.split(".");
  if (parts.length !== 3) return null;
  try {
    const base64 = parts[1].replace(/-/g, "+").replace(/_/g, "/");
    const json = atob(base64);
    const payload = JSON.parse(json);
    return typeof payload.exp === "number" ? payload.exp * 1000 : null;
  } catch {
    return null;
  }
}

function isTokenExpiringSoon(token, bufferMs = 5 * 60 * 1000) {
  const expMs = parseJwtExp(token);
  if (!expMs) return false;
  return Date.now() >= expMs - bufferMs;
}

async function refreshAccessToken() {
  const refreshToken = getRefreshToken();
  if (!refreshToken) return null;

  if (activeRefreshPromise) {
    return activeRefreshPromise;
  }

  activeRefreshPromise = (async () => {
    try {
      const res = await apiFetch("/auth/refresh", {
        method: "POST",
        body: JSON.stringify({ refresh_token: refreshToken }),
        timeoutMs: 12000,
      });
      if (!res.ok) {
        if (res.status === 401) {
          clearSession();
        }
        return null;
      }
      const data = await readApiJson(res);
      if (!data.token) {
        return null;
      }
      setSession(data.token, data.user || getUser(), data.refresh_token || refreshToken);
      return data.token;
    } catch {
      // Transient network error: do not wipe local session prematurely
      return null;
    } finally {
      activeRefreshPromise = null;
    }
  })();

  return activeRefreshPromise;
}

function requireAuth() {
  if (!getToken() && !getRefreshToken()) {
    window.location.href = "login.html";
  }
}

async function authFetch(path, options = {}) {
  const { _retried = false, ...fetchOptions } = options;
  let token = getToken();

  if ((!token || isTokenExpiringSoon(token)) && getRefreshToken()) {
    const refreshed = await refreshAccessToken();
    if (refreshed) {
      token = refreshed;
    }
  }

  if (!token) {
    clearSession();
    window.location.href = "login.html";
    throw new Error("Session expired. Please log in again.");
  }

  const headers = new Headers(fetchOptions.headers || {});
  headers.set("Authorization", `Bearer ${token}`);
  const res = await apiFetch(path, { ...fetchOptions, headers });

  if (res.status === 401) {
    if (!_retried && getRefreshToken()) {
      const newToken = await refreshAccessToken();
      if (newToken) {
        return authFetch(path, { ...fetchOptions, _retried: true });
      }
    }
    clearSession();
    window.location.href = "login.html";
    throw new Error("Session expired. Please log in again.");
  }

  return res;
}

// Keep session fresh gently while user has tab open
setInterval(() => {
  if (document.visibilityState === "visible" && getToken() && getRefreshToken()) {
    if (isTokenExpiringSoon(getToken(), 10 * 60 * 1000)) {
      refreshAccessToken();
    }
  }
}, 5 * 60 * 1000);
