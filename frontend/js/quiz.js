(function () {
  "use strict";

  function openSkillsQuiz(event) {
    if (event) event.preventDefault();
    window.location.href = "quiz.html";
  }

  document.addEventListener("DOMContentLoaded", function () {
    const quizButton = document.getElementById("chip-quiz-btn");
    if (quizButton) quizButton.addEventListener("click", openSkillsQuiz);
    const assessmentButton = document.getElementById("chip-assessment-btn");
    if (assessmentButton) assessmentButton.addEventListener("click", openSkillsQuiz);
  });

  window.launchCarrevoQuiz = openSkillsQuiz;
})();
