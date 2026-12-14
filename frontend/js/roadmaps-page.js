requireAuth();

const roadmapForm = document.getElementById("roadmap-form");
const careerInput = document.getElementById("career-select");
const roadmapStatus = document.getElementById("roadmap-status");
const roadmapResults = document.getElementById("roadmap-results");
const roadmapSubmit = document.getElementById("roadmap-submit");
let activeRoadmap = null;
let selectedLevel = "all";
let savingStep = false;

function escapeRoadmapText(value) {
  return String(value == null ? "" : value)
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
}

async function loadCareerPaths() {
  try {
    const response = await apiFetch("/roadmaps");
    const data = await readApiJson(response);
    if (!response.ok) throw new Error(data.error || "Could not load career paths.");
    const suggestions = document.getElementById("career-suggestions");
    suggestions.innerHTML = "";
    (data.roadmaps || []).forEach((roadmap) => {
      const option = document.createElement("option");
      option.value = roadmap.career;
      suggestions.appendChild(option);
    });
    if (!data.roadmaps || !data.roadmaps.length) roadmapStatus.textContent = "Enter any career or subject to create a roadmap.";
  } catch (error) {
    roadmapStatus.textContent = `${error.message || "Could not load suggestions."} You can still enter a career manually.`;
  }
}

function getStepLevel(index, total) {
  const third = Math.max(1, Math.ceil(total / 3));
  if (index < third) return "beginner";
  if (index < third * 2) return "intermediate";
  return "advanced";
}

function renderRoadmap() {
  if (!activeRoadmap) return;
  const allSteps = activeRoadmap.roadmap || [];
  const completed = allSteps.filter((step) => ["completed", "already known"].includes(String(step.status).toLowerCase())).length;
  const percent = allSteps.length ? Math.round((completed / allSteps.length) * 100) : 0;
  const visibleSteps = allSteps.map((step, index) => ({ ...step, index, level: step.level || getStepLevel(index, allSteps.length) }))
    .filter((step) => selectedLevel === "all" || step.level === selectedLevel);

  roadmapResults.innerHTML = `
    <div class="roadmap-result-heading">
      <div>
        <p class="eyebrow">${escapeRoadmapText(activeRoadmap.career || "Career path")}</p>
        <h2>${escapeRoadmapText(activeRoadmap.title || "Learning Roadmap")}</h2>
        <p class="muted-copy">${escapeRoadmapText(activeRoadmap.estimated_duration || "Personalized learning plan")}</p>
      </div>
      <label class="level-filter">Show level
        <select id="roadmap-level-filter">
          <option value="all">All levels</option>
          <option value="beginner">Beginner</option>
          <option value="intermediate">Intermediate</option>
          <option value="advanced">Advanced</option>
        </select>
      </label>
    </div>
    <div class="progress-summary">
      <div class="progress-label"><span>${completed} of ${allSteps.length} stages completed</span><strong>${percent}%</strong></div>
      <div class="progress-track"><div class="progress-fill" style="width:${percent}%"></div></div>
    </div>
    ${visibleSteps.length ? `<div class="roadmap-stage-list">${visibleSteps.map((step) => `
      <article class="roadmap-stage">
        <div class="stage-number">${step.index + 1}</div>
        <div class="stage-main">
          <div class="stage-title-row">
            <div><span class="level-tag ${step.level}">${step.level}</span><h3>${escapeRoadmapText(step.phase || step.skill)}</h3></div>
            <span class="status-pill ${String(step.status).toLowerCase().includes("completed") ? "done" : ""}">${escapeRoadmapText(step.status || "Not Started")}</span>
          </div>
          <p class="stage-skill">${escapeRoadmapText(step.skill)}</p>
          ${step.topics && step.topics.length ? `<div class="stage-detail"><strong>Topics</strong><ul>${step.topics.map((topic) => `<li>${escapeRoadmapText(topic)}</li>`).join("")}</ul></div>` : ""}
          ${step.required_tools && step.required_tools.length ? `<p class="stage-detail"><strong>Tools:</strong> ${step.required_tools.map(escapeRoadmapText).join(" · ")}</p>` : ""}
          ${step.estimated_time ? `<p class="stage-detail"><strong>Estimated time:</strong> ${escapeRoadmapText(step.estimated_time)}</p>` : ""}
          ${step.practice_project ? `<p class="stage-project"><strong>Practice project</strong><br>${escapeRoadmapText(step.practice_project)}</p>` : ""}
          <button type="button" class="btn-secondary roadmap-toggle" data-step-index="${step.index}" ${savingStep ? "disabled" : ""}>
            ${String(step.status).toLowerCase() === "completed" ? "Mark pending" : "Mark complete"}
          </button>
        </div>
      </article>`).join("")}</div>` : '<p class="empty-inline">No stages in this level.</p>'}
    ${activeRoadmap.portfolio_projects && activeRoadmap.portfolio_projects.length ? `
      <details class="portfolio-details"><summary>Portfolio project ideas</summary><ul>${activeRoadmap.portfolio_projects.map((project) => `<li>${escapeRoadmapText(project)}</li>`).join("")}</ul></details>` : ""}`;

  document.getElementById("roadmap-level-filter").value = selectedLevel;
  document.getElementById("roadmap-level-filter").addEventListener("change", (event) => {
    selectedLevel = event.target.value;
    renderRoadmap();
  });
  roadmapResults.querySelectorAll(".roadmap-toggle").forEach((button) => {
    button.addEventListener("click", () => updateRoadmapStep(Number(button.dataset.stepIndex)));
  });
}

async function updateRoadmapStep(index) {
  if (!activeRoadmap || savingStep) return;
  const step = activeRoadmap.roadmap[index];
  if (!step) return;
  const nextStatus = String(step.status).toLowerCase() === "completed" ? "Not Started" : "Completed";
  savingStep = true;
  roadmapStatus.textContent = "Saving your progress…";
  renderRoadmap();
  try {
    const response = await authFetch("/learning-roadmap/progress", {
      method: "POST",
      body: JSON.stringify({
        career: activeRoadmap.career,
        step_index: index,
        skill: step.skill,
        status: nextStatus,
      }),
    });
    const data = await readApiJson(response);
    if (!response.ok) throw new Error(data.error || "Could not save your progress.");
    step.status = data.record && data.record.status ? data.record.status : nextStatus;
    roadmapStatus.textContent = "Progress saved to your account.";
  } catch (error) {
    roadmapStatus.textContent = error.message || "Could not save your progress.";
  } finally {
    savingStep = false;
    renderRoadmap();
  }
}

roadmapForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (roadmapSubmit.disabled) return;
  const career = careerInput.value.trim();
  if (!career) {
    roadmapStatus.textContent = "Enter a career or subject first.";
    return;
  }
  roadmapSubmit.disabled = true;
  roadmapSubmit.textContent = "Building roadmap…";
  roadmapStatus.textContent = "Loading your personalized roadmap…";
  try {
    const skills = document.getElementById("known-skills").value
      .split(",").map((skill) => skill.trim()).filter(Boolean);
    const response = await authFetch("/learning-roadmap", {
      method: "POST",
      body: JSON.stringify({ career, skills }),
    });
    const data = await readApiJson(response);
    if (!response.ok) throw new Error(data.error || "Could not create the roadmap.");
    activeRoadmap = data;
    selectedLevel = "all";
    renderRoadmap();
    roadmapStatus.textContent = "";
  } catch (error) {
    roadmapStatus.textContent = error.message || "Could not create the roadmap.";
  } finally {
    roadmapSubmit.disabled = false;
    roadmapSubmit.textContent = "Generate roadmap";
  }
});

loadCareerPaths();
