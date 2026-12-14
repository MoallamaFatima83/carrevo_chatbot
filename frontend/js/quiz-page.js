requireAuth();

const quizTopic = document.getElementById("quiz-topic");
const quizDifficulty = document.getElementById("quiz-difficulty");
const quizCount = document.getElementById("quiz-count");
const quizStart = document.getElementById("quiz-start");
const quizStatus = document.getElementById("quiz-status");
const quizForm = document.getElementById("quiz-page-form");
const quizResult = document.getElementById("quiz-page-result");
let activeQuestions = [];
let activeQuizId = null;
let quizBusy = false;

function escapeQuizText(value) {
  return String(value == null ? "" : value)
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
}

async function loadQuizTopics() {
  try {
    const response = await apiFetch("/quiz");
    const data = await readApiJson(response);
    if (!response.ok) throw new Error(data.error || "Quiz topics could not be loaded.");
    const topics = [...new Set((data.questions || []).map((question) => question.skill_tag).filter(Boolean))].sort();
    const topicList = document.getElementById("quiz-topics");
    topics.forEach((topic) => {
      const option = document.createElement("option");
      option.value = topic;
      topicList.appendChild(option);
    });
    quizStatus.textContent = `${topics.length} existing question-bank topics. Enter a subject to generate a focused quiz, or leave it blank to use the existing bank.`;
  } catch (error) {
    quizStatus.textContent = error.message || "Could not load existing quiz topics.";
  }
}

function renderQuizQuestions() {
  quizForm.innerHTML = `
    <div class="quiz-question-list">${activeQuestions.map((question, index) => `
      <fieldset class="assessment-question">
        <legend><span class="level-tag beginner">${escapeQuizText(question.skill_tag)}</span> ${index + 1}. ${escapeQuizText(question.question)}</legend>
        <div class="assessment-options">${Object.entries(question.options).map(([key, value]) => `
          <label class="assessment-option">
            <input type="radio" name="quiz-${question.id}" value="${escapeQuizText(key)}" required>
            <span><strong>${escapeQuizText(key.toUpperCase())}.</strong> ${escapeQuizText(value)}</span>
          </label>`).join("")}</div>
      </fieldset>`).join("")}</div>
    <button type="submit" class="btn-primary" id="quiz-submit">Submit quiz</button>`;
  quizStatus.textContent = `${activeQuestions.length} question${activeQuestions.length === 1 ? "" : "s"} loaded.`;
}

async function startQuiz() {
  if (quizBusy) return;
  const topic = quizTopic.value.trim();
  if (topic.length > 120) {
    quizStatus.textContent = "Topic must be 120 characters or fewer.";
    return;
  }
  if (!topic && (quizDifficulty.value !== "beginner" || Number(quizCount.value) !== 5)) {
    quizStatus.textContent = "Enter a topic to customize difficulty or question count.";
    return;
  }
  quizBusy = true;
  quizStart.disabled = true;
  quizStart.textContent = "Loading…";
  quizForm.innerHTML = "";
  quizResult.classList.add("hidden");
  quizStatus.textContent = "Preparing questions…";
  activeQuestions = [];
  activeQuizId = null;
  try {
    let response;
    if (!topic) {
      response = await apiFetch("/quiz");
    } else {
      response = await apiFetch("/quiz/generate", {
        method: "POST",
        body: JSON.stringify({
          topic,
          difficulty: quizDifficulty.value,
          count: Number(quizCount.value),
        }),
      });
    }
    const data = await readApiJson(response);
    if (!response.ok) throw new Error(data.error || "Could not load quiz questions.");
    activeQuestions = data.questions || [];
    activeQuizId = data.quiz_id || null;
    if (!activeQuestions.length) throw new Error("No questions are available for this topic.");
    renderQuizQuestions();
  } catch (error) {
    quizStatus.textContent = error.message || "Could not start the quiz.";
  } finally {
    quizBusy = false;
    quizStart.disabled = false;
    quizStart.textContent = "Start quiz";
  }
}

quizForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (quizBusy || !activeQuestions.length) return;
  const answers = {};
  activeQuestions.forEach((question) => {
    const selected = quizForm.querySelector(`input[name="quiz-${question.id}"]:checked`);
    if (selected) answers[String(question.id)] = selected.value;
  });
  if (Object.keys(answers).length !== activeQuestions.length) {
    quizStatus.textContent = "Answer every question before submitting.";
    return;
  }

  quizBusy = true;
  const submitButton = document.getElementById("quiz-submit");
  submitButton.disabled = true;
  submitButton.textContent = "Scoring…";
  quizStatus.textContent = "Scoring your answers…";
  try {
    const payload = { answers };
    if (activeQuizId) payload.quiz_id = activeQuizId;
    else payload.skill_tag = quizTopic.value.trim();
    const response = await apiFetch("/quiz/submit", {
      method: "POST",
      body: JSON.stringify(payload),
    });
    const result = await readApiJson(response);
    if (!response.ok) throw new Error(result.error || "Quiz could not be submitted.");

    const byTopic = new Map();
    (result.breakdown || []).forEach((entry) => {
      const topic = entry.skill_tag || "Selected topic";
      const counts = byTopic.get(topic) || { correct: 0, total: 0 };
      counts.total += 1;
      if (entry.correct) counts.correct += 1;
      byTopic.set(topic, counts);
    });
    const strongAreas = [...byTopic].filter(([, counts]) => counts.correct === counts.total).map(([topic]) => topic);
    const focusAreas = [...byTopic].filter(([, counts]) => counts.correct < counts.total).map(([topic]) => topic);
    quizResult.innerHTML = `
      <div class="assessment-score"><strong>${result.score}/${result.total}</strong><span>${result.percentage}% · ${result.percentage >= 80 ? "Excellent work" : result.percentage >= 50 ? "Good progress" : "Keep practicing"}</span></div>
      <div class="results-columns">
        <section><h3>Strong areas</h3>${strongAreas.length ? strongAreas.map((topic) => `<span class="skill-chip good">${escapeQuizText(topic)}</span>`).join("") : "<p>Review the topics below to build a stronger base.</p>"}</section>
        <section><h3>Areas to practice</h3>${focusAreas.length ? focusAreas.map((topic) => `<span class="skill-chip focus">${escapeQuizText(topic)}</span>`).join("") : "<p>All assessed answers were correct.</p>"}</section>
      </div>
      ${focusAreas.length ? `<p class="suggestion-copy"><strong>Suggested next step:</strong> Review ${focusAreas.map(escapeQuizText).join(", ")} and try another practice set.</p>` : ""}
      <h2>Answer review</h2>
      <div class="quiz-review-list">${(result.breakdown || []).map((entry, index) => {
        const question = activeQuestions[index];
        const correctAnswer = question && question.options[entry.correct_answer];
        return `<article class="quiz-review-item ${entry.correct ? "correct" : "incorrect"}">
          <strong>${entry.correct ? "Correct" : "Review"} · ${escapeQuizText(entry.skill_tag)}</strong>
          <p>${escapeQuizText(question ? question.question : "")}</p>
          ${!entry.correct ? `<p>Correct answer: <strong>${escapeQuizText(entry.correct_answer.toUpperCase())}. ${escapeQuizText(correctAnswer || "")}</strong></p>` : ""}
          ${entry.explanation ? `<p>${escapeQuizText(entry.explanation)}</p>` : ""}
        </article>`;
      }).join("")}</div>`;
    quizResult.classList.remove("hidden");
    quizStatus.textContent = "Quiz complete.";
  } catch (error) {
    quizStatus.textContent = error.message || "Could not submit the quiz.";
    submitButton.disabled = false;
    submitButton.textContent = "Submit quiz";
  } finally {
    quizBusy = false;
  }
});

quizStart.addEventListener("click", startQuiz);
loadQuizTopics();
