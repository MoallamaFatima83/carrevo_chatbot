requireAuth();

const assessmentForm = document.getElementById("assessment-form");
const assessmentStatus = document.getElementById("assessment-status");
const assessmentResults = document.getElementById("assessment-results");
const assessmentSubmit = document.createElement("button");
assessmentSubmit.className = "btn-primary";
assessmentSubmit.type = "submit";
assessmentSubmit.textContent = "Submit assessment";
let assessmentQuestions = [];
let assessmentBusy = false;

function escapeAssessmentText(value) {
  return String(value == null ? "" : value)
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
}

async function loadAssessmentQuestions() {
  assessmentQuestions = [];
  assessmentResults.classList.add("hidden");
  assessmentForm.innerHTML = "";
  assessmentStatus.textContent = "Loading questions…";
  try {
    const response = await apiFetch("/quiz");
    const data = await readApiJson(response);
    if (!response.ok) throw new Error(data.error || "Questions could not be loaded.");
    assessmentQuestions = data.questions || [];
    if (!assessmentQuestions.length) {
      assessmentStatus.textContent = "No assessment questions are available.";
      return;
    }
    assessmentForm.innerHTML = `
      <div class="assessment-question-list">${assessmentQuestions.map((question, index) => `
        <fieldset class="assessment-question">
          <legend><span class="level-tag beginner">${escapeAssessmentText(question.skill_tag)}</span> ${index + 1}. ${escapeAssessmentText(question.question)}</legend>
          <div class="assessment-options">${Object.entries(question.options).map(([key, value]) => `
            <label class="assessment-option">
              <input type="radio" name="question-${question.id}" value="${escapeAssessmentText(key)}" required>
              <span><strong>${escapeAssessmentText(key.toUpperCase())}.</strong> ${escapeAssessmentText(value)}</span>
            </label>`).join("")}</div>
        </fieldset>`).join("")}</div>`;
    assessmentForm.appendChild(assessmentSubmit);
    assessmentStatus.textContent = `${assessmentQuestions.length} questions across ${new Set(assessmentQuestions.map((question) => question.skill_tag)).size} skill areas.`;
  } catch (error) {
    assessmentStatus.textContent = error.message || "Could not load assessment questions.";
  }
}

assessmentForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (assessmentBusy || !assessmentQuestions.length) return;
  const answers = {};
  assessmentQuestions.forEach((question) => {
    const selected = assessmentForm.querySelector(`input[name="question-${question.id}"]:checked`);
    if (selected) answers[String(question.id)] = selected.value;
  });
  if (Object.keys(answers).length !== assessmentQuestions.length) {
    assessmentStatus.textContent = "Answer every question before submitting.";
    return;
  }

  assessmentBusy = true;
  assessmentSubmit.disabled = true;
  assessmentSubmit.textContent = "Scoring…";
  assessmentStatus.textContent = "Scoring your answers and finding career matches…";
  try {
    const scoreResponse = await apiFetch("/quiz/submit", {
      method: "POST",
      body: JSON.stringify({ answers }),
    });
    const scoreData = await readApiJson(scoreResponse);
    if (!scoreResponse.ok) throw new Error(scoreData.error || "Assessment could not be scored.");

    const strengths = scoreData.breakdown.filter((entry) => entry.correct).map((entry) => entry.skill_tag);
    const focusAreas = scoreData.breakdown.filter((entry) => !entry.correct).map((entry) => entry.skill_tag);
    const uniqueStrengths = [...new Set(strengths)];
    const uniqueFocus = [...new Set(focusAreas)];
    let recommendations = [];
    if (uniqueStrengths.length) {
      const recommendationResponse = await apiFetch("/skills/analyze", {
        method: "POST",
        body: JSON.stringify({ skills: uniqueStrengths, top_n: 3 }),
      });
      const recommendationData = await readApiJson(recommendationResponse);
      if (recommendationResponse.ok) recommendations = recommendationData.recommendations || [];
    }

    assessmentResults.innerHTML = `
      <div class="assessment-score"><strong>${scoreData.score}/${scoreData.total}</strong><span>${scoreData.percentage}% · ${scoreData.percentage >= 80 ? "Strong result" : scoreData.percentage >= 50 ? "Good progress" : "Keep practicing"}</span></div>
      <div class="results-columns">
        <section><h3>Strong areas</h3>${uniqueStrengths.length ? uniqueStrengths.map((skill) => `<span class="skill-chip good">${escapeAssessmentText(skill)}</span>`).join("") : "<p>Review the topics below to build a stronger base.</p>"}</section>
        <section><h3>Areas to practice</h3>${uniqueFocus.length ? uniqueFocus.map((skill) => `<span class="skill-chip focus">${escapeAssessmentText(skill)}</span>`).join("") : "<p>All assessed answers were correct.</p>"}</section>
      </div>
      ${uniqueFocus.length ? `<p class="suggestion-copy"><strong>Next step:</strong> Review ${uniqueFocus.map(escapeAssessmentText).join(", ")} and try the topic-specific quiz.</p>` : ""}
      ${recommendations.length ? `<section class="recommendation-list"><h3>Career matches based on your strengths</h3>${recommendations.map((item) => `<article class="recommendation-card"><strong>${escapeAssessmentText(item.title || item.career || "Career option")}</strong><p>${escapeAssessmentText(item.description || item.reason || "")}</p></article>`).join("")}</section>` : ""}`;
    assessmentResults.classList.remove("hidden");
    assessmentStatus.textContent = "Assessment complete.";
  } catch (error) {
    assessmentStatus.textContent = error.message || "Could not complete the assessment.";
  } finally {
    assessmentBusy = false;
    assessmentSubmit.disabled = false;
    assessmentSubmit.textContent = "Submit assessment";
  }
});

document.getElementById("assessment-retry").addEventListener("click", loadAssessmentQuestions);
loadAssessmentQuestions();
