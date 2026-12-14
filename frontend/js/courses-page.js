requireAuth();

const courseList = document.getElementById("course-list");
const courseSearch = document.getElementById("course-search");
const courseSearchForm = document.getElementById("course-search-form");
const courseSearchSubmit = document.getElementById("course-search-submit");
const courseSuggestions = document.getElementById("course-suggestions");
const courseCategory = document.getElementById("course-category");
const courseStatus = document.getElementById("course-status");
const courseDetail = document.getElementById("course-detail");
const courseQuestionForm = document.getElementById("course-question-form");
const courseQuestion = document.getElementById("course-question");
const courseQuestionSubmit = document.getElementById("course-question-submit");
const courseQuestionStatus = document.getElementById("course-question-status");
const courseQuestionResult = document.getElementById("course-question-result");
let allCourses = [];
let allCareers = [];
let catalogSuggestions = [];
let selectedResultKey = null;
let activeSearchResults = null;
let askingCourseQuestion = false;
let searchingCourses = false;

function escapeCourseText(value) {
  return String(value == null ? "" : value)
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
}

function normalizeCourseSearchText(value) {
  return String(value || "").toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();
}

function toCourseResult(course) {
  return {
    type: "course",
    id: course.id,
    name: course.name,
    category: course.category,
    summary: course.intro,
    learning_time: course.learning_time,
    related_skills: course.related_skills || [],
  };
}

function toCareerResult(career) {
  return {
    type: "career",
    id: career.id,
    name: career.title,
    category: career.category || "Career",
    summary: career.description,
    required_skills: career.required_skills || [],
    avg_salary_range: career.avg_salary_range || "",
  };
}

function getLocalResults() {
  const search = normalizeCourseSearchText(courseSearch.value);
  const queryTokens = search.split(/\s+/).filter(Boolean);
  const category = courseCategory.value;
  const courses = allCourses.filter((course) => {
    const text = normalizeCourseSearchText([
      course.name,
      course.category,
      course.intro,
      ...(course.related_skills || []),
    ].join(" "));
    return (!category || course.category === category)
      && queryTokens.every((token) => text.includes(token));
  }).map(toCourseResult);
  if (!search || category) return courses;

  const careers = allCareers.filter((career) => {
    const text = normalizeCourseSearchText([
      career.title,
      career.category,
      career.description,
      ...(career.required_skills || []),
    ].join(" "));
    return queryTokens.every((token) => text.includes(token));
  }).map(toCareerResult);
  return [...courses, ...careers];
}

function renderResultCards(results, emptyMessage) {
  courseList.innerHTML = results.length ? results.map((result, index) => `
    <button type="button" class="course-card${selectedResultKey === `${result.type}:${result.id}` ? " selected" : ""}" data-result-index="${index}" aria-pressed="${selectedResultKey === `${result.type}:${result.id}`}">
      <span class="status-pill">${escapeCourseText(result.category || (result.type === "career" ? "Career" : "Course"))}</span>
      <strong>${escapeCourseText(result.name)}</strong>
      <span>${escapeCourseText(result.summary || "")}</span>
      <small>${escapeCourseText(result.learning_time || result.avg_salary_range || (result.type === "career" ? "Career guide" : "Select for details"))}</small>
    </button>`).join("") : `<p class="empty-inline">${escapeCourseText(emptyMessage)}</p>`;

  courseList.querySelectorAll("[data-result-index]").forEach((button) => {
    button.addEventListener("click", () => {
      const result = results[Number(button.dataset.resultIndex)];
      if (result) openCourseResult(result);
    });
  });
}

function renderCourseList() {
  activeSearchResults = null;
  const visible = getLocalResults();
  renderResultCards(
    visible,
    courseSearch.value.trim()
      ? "No local match yet. Press Search to look up this custom topic."
      : "No courses are available right now."
  );
  const search = courseSearch.value.trim();
  courseStatus.textContent = search
    ? (visible.length
      ? `${visible.length} local result${visible.length === 1 ? "" : "s"} shown. Press Search for a full lookup.`
      : "No local match. Press Search to search your custom topic.")
    : `${visible.length} course${visible.length === 1 ? "" : "s"} shown`;
}

function populateCourseSuggestions() {
  const suggestions = new Set(catalogSuggestions);
  allCourses.forEach((course) => {
    if (course.name) suggestions.add(course.name);
    (course.related_skills || []).forEach((skill) => suggestions.add(skill));
  });
  allCareers.forEach((career) => {
    if (career.title) suggestions.add(career.title);
    (career.required_skills || []).forEach((skill) => suggestions.add(skill));
  });
  courseSuggestions.replaceChildren(...[...suggestions].sort().map((value) => {
    const option = document.createElement("option");
    option.value = value;
    return option;
  }));
}

function renderCourseDetail(course, careers) {
  const levels = ["beginner", "intermediate", "advanced"];
  const levelsHtml = levels.map((level) => {
    const data = course[level];
    if (!data) return "";
    const topicItems = data.topics || [];
    const projects = data.exercises || data.assignments || data.mini_projects || data.major_projects || [];
    return `<section class="course-level">
      <div class="stage-title-row"><h3>${level[0].toUpperCase() + level.slice(1)}</h3><span class="level-tag ${level}">${level}</span></div>
      ${topicItems.length ? `<h4>Skills and topics</h4><ul class="topic-list">${topicItems.map((topic) => `<li>${escapeCourseText(topic)}</li>`).join("")}</ul>` : ""}
      ${projects.length ? `<h4>Practice and projects</h4><ul class="topic-list">${projects.map((project) => `<li>${escapeCourseText(project)}</li>`).join("")}</ul>` : ""}
    </section>`;
  }).join("");

  courseDetail.innerHTML = `
    <p class="eyebrow">${escapeCourseText(course.category)}</p>
    <h2>${escapeCourseText(course.name)}</h2>
    <p class="course-intro">${escapeCourseText(course.intro)}</p>
    ${course.definition ? `<p class="muted-copy">${escapeCourseText(course.definition)}</p>` : ""}
    <div class="course-facts">
      <div><span>Estimated learning time</span><strong>${escapeCourseText(course.learning_time || "Flexible")}</strong></div>
      <div><span>Prerequisites</span><strong>${escapeCourseText((course.prerequisites || []).join(", ") || "No formal prerequisites listed")}</strong></div>
    </div>
    ${course.related_skills && course.related_skills.length ? `<section class="course-section"><h3>Related skills</h3>${course.related_skills.map((skill) => `<span class="skill-chip">${escapeCourseText(skill)}</span>`).join("")}</section>` : ""}
    ${levelsHtml}
    ${careers.length ? `<section class="course-section"><h3>Related career opportunities</h3>${careers.map((career) => `
      <article class="recommendation-card"><strong>${escapeCourseText(career.title)}</strong><p>${escapeCourseText(career.description)}</p><small>${escapeCourseText(career.avg_salary_range || "")}</small></article>`).join("")}</section>` : ""}
    ${course.interview_questions && course.interview_questions.length ? `<details class="portfolio-details"><summary>Course interview questions</summary>${course.interview_questions.map((item) => `<p><strong>${escapeCourseText(item.q)}</strong><br>${escapeCourseText(item.a)}</p>`).join("")}</details>` : ""}
    ${course.learning_resources && course.learning_resources.length ? `<section class="course-section"><h3>Learning resources</h3><ul>${course.learning_resources.map((item) => `<li>${escapeCourseText(item)}</li>`).join("")}</ul></section>` : ""}
    ${course.next_steps && course.next_steps.length ? `<section class="course-section"><h3>Next steps</h3><ul>${course.next_steps.map((item) => `<li>${escapeCourseText(item)}</li>`).join("")}</ul></section>` : ""}`;
}

async function loadCourseDetail(courseId) {
  selectedResultKey = `course:${courseId}`;
  renderResultCards(activeSearchResults || getLocalResults(), "");
  courseDetail.innerHTML = '<p class="loading-state">Loading course details…</p>';
  try {
    const response = await apiFetch(`/courses/${encodeURIComponent(courseId)}`);
    const data = await readApiJson(response);
    if (!response.ok) throw new Error(data.error || "Course details could not be loaded.");
    renderCourseDetail(data.course, data.career_opportunities || []);
  } catch (error) {
    courseDetail.innerHTML = `<p class="error-copy">${escapeCourseText(error.message || "Course details could not be loaded.")}</p>`;
  }
}

function renderCareerDetail(career) {
  const listSection = (heading, values) => {
    const items = Array.isArray(values) ? values.filter(Boolean) : [];
    return items.length
      ? `<section class="course-section"><h3>${escapeCourseText(heading)}</h3><ul>${items.map((item) => `<li>${escapeCourseText(item)}</li>`).join("")}</ul></section>`
      : "";
  };
  courseDetail.innerHTML = `
    <p class="eyebrow">${escapeCourseText(career.category || "Career")}</p>
    <h2>${escapeCourseText(career.name)}</h2>
    <p class="course-intro">${escapeCourseText(career.summary || "No local description is available.")}</p>
    ${career.avg_salary_range ? `<div class="course-facts"><div><span>Salary information</span><strong>${escapeCourseText(career.avg_salary_range)}</strong></div></div>` : ""}
    ${listSection("Related skills", career.required_skills)}
    ${listSection("Tools", career.required_tools)}
    ${listSection("Responsibilities", career.responsibilities)}
    ${career.beginner_entry_path ? `<section class="course-section"><h3>Entry path</h3><p>${escapeCourseText(career.beginner_entry_path)}</p></section>` : ""}
    ${listSection("Recommended courses", career.recommended_courses)}`;
}

function renderExternalCourseGuide(data, query) {
  courseDetail.replaceChildren();
  const heading = document.createElement("h2");
  heading.textContent = query;
  const label = document.createElement("p");
  label.className = "eyebrow";
  label.textContent = "Web-researched learning guide";
  const answer = document.createElement("div");
  answer.className = "course-search-answer";
  answer.textContent = data.answer || "";
  const verification = document.createElement("p");
  verification.className = data.verified ? "course-search-verification" : "course-search-verification unverified";
  verification.textContent = data.verified
    ? "Research includes linked web sources. Check official institution or regulator pages for current eligibility and licensing."
    : "AI guidance only; no verifiable web sources were returned. Confirm eligibility and licensing with official sources.";
  courseDetail.append(label, heading, verification, answer);

  const sources = Array.isArray(data.sources) ? data.sources : [];
  if (sources.length) {
    const section = document.createElement("section");
    section.className = "course-section";
    const title = document.createElement("h3");
    title.textContent = "Sources";
    const list = document.createElement("ul");
    sources.forEach((source) => {
      let url;
      try {
        url = new URL(source.link);
      } catch {
        return;
      }
      if (!["http:", "https:"].includes(url.protocol)) return;
      const item = document.createElement("li");
      const link = document.createElement("a");
      link.href = url.href;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
      link.textContent = source.title || url.hostname;
      item.appendChild(link);
      if (source.snippet) {
        const snippet = document.createElement("p");
        snippet.textContent = source.snippet;
        item.appendChild(snippet);
      }
      list.appendChild(item);
    });
    section.append(title, list);
    courseDetail.appendChild(section);
  }
}

function openCourseResult(result) {
  if (result.type === "course") {
    loadCourseDetail(result.id);
    return;
  }
  selectedResultKey = `${result.type}:${result.id}`;
  renderResultCards(activeSearchResults || getLocalResults(), "");
  if (result.type === "career") {
    renderCareerDetail(result);
  } else if (result.type === "external") {
    renderExternalCourseGuide(result.data, result.query);
  }
}

async function searchCourseKnowledge() {
  const query = courseSearch.value.trim();
  if (!query || searchingCourses) {
    if (!query) courseStatus.textContent = "Enter a course, career, subject, or skill to search.";
    return;
  }
  searchingCourses = true;
  courseSearchSubmit.disabled = true;
  courseSearchSubmit.textContent = "Searching…";
  courseStatus.textContent = "Searching local course and career knowledge…";
  courseList.innerHTML = "";
  courseDetail.innerHTML = '<p class="loading-state">Searching the catalogue and available web sources…</p>';
  try {
    const response = await apiFetch(`/courses/search?q=${encodeURIComponent(query)}`, { timeoutMs: 60000 });
    const data = await readApiJson(response);
    if (!response.ok) throw new Error(data.error || "Search could not be completed.");

    if (data.local && Array.isArray(data.results) && data.results.length) {
      activeSearchResults = data.results;
      renderResultCards(activeSearchResults, "No local results were found.");
      courseStatus.textContent = `${activeSearchResults.length} relevant local result${activeSearchResults.length === 1 ? "" : "s"} found.`;
      openCourseResult(activeSearchResults[0]);
      return;
    }

    if (typeof data.answer === "string" && data.answer.trim()) {
      const result = {
        type: "external",
        id: "web-search",
        name: query,
        category: "Web research",
        summary: "Source-grounded guidance for this custom topic.",
        query,
        data,
      };
      activeSearchResults = [result];
      renderResultCards(activeSearchResults, "No reliable results were found.");
      courseStatus.textContent = data.verified
        ? "Relevant web-researched guidance found."
        : "AI guidance found; sources could not be independently verified.";
      openCourseResult(result);
      return;
    }
    throw new Error("No reliable result was returned for this topic.");
  } catch (error) {
    activeSearchResults = null;
    courseStatus.textContent = error.message || "Search failed. Please try again.";
    courseList.innerHTML = "";
    courseDetail.innerHTML = `<p class="error-copy">${escapeCourseText(error.message || "Search failed. Please try again.")}</p>`;
  } finally {
    searchingCourses = false;
    courseSearchSubmit.disabled = false;
    courseSearchSubmit.textContent = "Search";
  }
}

async function loadCourses() {
  try {
    const [courseResponse, careerResponse] = await Promise.all([
      apiFetch("/courses"),
      apiFetch("/careers"),
    ]);
    const [courseData, careerData] = await Promise.all([
      readApiJson(courseResponse),
      readApiJson(careerResponse),
    ]);
    if (!courseResponse.ok) throw new Error(courseData.error || "Courses could not be loaded.");
    allCourses = Array.isArray(courseData.courses) ? courseData.courses : [];
    allCareers = careerResponse.ok && Array.isArray(careerData.careers) ? careerData.careers : [];
    catalogSuggestions = Array.isArray(courseData.suggestions) ? courseData.suggestions : [];
    const categories = [...new Set(allCourses.map((course) => course.category).filter(Boolean))].sort();
    categories.forEach((category) => {
      const option = document.createElement("option");
      option.value = category;
      option.textContent = category;
      courseCategory.appendChild(option);
    });
    populateCourseSuggestions();
    renderCourseList();
    if (allCourses.length) await loadCourseDetail(allCourses[0].id);
  } catch (error) {
    courseStatus.textContent = error.message || "Could not load courses.";
    courseList.innerHTML = "";
  }
}

courseSearch.addEventListener("input", renderCourseList);
courseCategory.addEventListener("change", renderCourseList);
courseSearchForm.addEventListener("submit", (event) => {
  event.preventDefault();
  searchCourseKnowledge();
});
courseQuestionForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const question = courseQuestion.value.trim();
  if (!question || askingCourseQuestion) return;
  askingCourseQuestion = true;
  courseQuestionSubmit.disabled = true;
  courseQuestionSubmit.textContent = "Asking…";
  courseQuestionStatus.textContent = "Getting guidance…";
  courseQuestionResult.classList.add("hidden");
  try {
    let sessionId = sessionStorage.getItem("carrevo_course_session");
    if (!sessionId) {
      sessionId = crypto.randomUUID();
      sessionStorage.setItem("carrevo_course_session", sessionId);
    }
    const response = await authFetch("/chat", {
      method: "POST",
      body: JSON.stringify({ message: question, session_id: sessionId }),
    });
    const data = await readApiJson(response);
    if (!response.ok) throw new Error(data.error || "Carrevo could not answer this question.");
    courseQuestionResult.textContent = data.reply || "No answer was returned.";
    courseQuestionResult.classList.remove("hidden");
    courseQuestionStatus.textContent = data.mode === "ai"
      ? "AI-generated learning guidance. Verify formal prerequisites and licensing with official sources."
      : "Local learning guidance. Formal requirements may need verification with official sources.";
  } catch (error) {
    courseQuestionStatus.textContent = error.message || "Could not get guidance.";
  } finally {
    askingCourseQuestion = false;
    courseQuestionSubmit.disabled = false;
    courseQuestionSubmit.textContent = "Ask Carrevo";
  }
});
loadCourses();
