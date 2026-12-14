requireAuth();

const prepForm = document.getElementById("career-prep-form");
const prepMode = document.getElementById("prep-mode");
const resumeTemplate = document.getElementById("resume-template");
const resumeTemplateGroup = document.getElementById("resume-template-group");
const prepSubmit = document.getElementById("prep-submit");
const prepStatus = document.getElementById("prep-status");
const prepResult = document.getElementById("prep-result");
let prepBusy = false;

function updatePrepLabel() {
  const isResume = prepMode.value === "resume";
  prepSubmit.textContent = isResume ? "Create resume draft" : "Prepare interview";
  resumeTemplateGroup.classList.toggle("hidden", !isResume);
}

prepMode.addEventListener("change", updatePrepLabel);

prepForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (prepBusy) return;
  const role = document.getElementById("target-role").value.trim();
  const level = document.getElementById("experience-level").value;
  const details = document.getElementById("candidate-details").value.trim();
  if (!role) {
    prepStatus.textContent = "Enter the role you are preparing for.";
    return;
  }

  const prompt = prepMode.value === "resume"
    ? `Create a readable ${level.toLowerCase()} resume draft for the target role "${role}" using a ${resumeTemplate.options[resumeTemplate.selectedIndex].textContent} layout. Adapt sections and examples to this profession. Use only the accurate candidate details below. Include relevant sections such as summary/objective, education or training, role-specific skills, work/placement/volunteering, and credentials; include projects or a portfolio only when appropriate. Use [placeholders] for missing facts; never invent employers, metrics, qualifications, licensing, or experience. Remind the candidate to verify official eligibility and credential requirements for regulated professions. Candidate details: ${details || "No candidate details provided; use clearly marked placeholders."}`
    : `Prepare me for a ${level.toLowerCase()} interview for "${role}". Provide 8 relevant questions with concise example answer frameworks, preparation tips, and a few questions I can ask the interviewer. Tailor to this profession and distinguish examples from the candidate's actual experience; never invent personal history. Candidate details: ${details || "No candidate details provided; use clearly marked placeholders."}`;

  prepBusy = true;
  prepSubmit.disabled = true;
  updatePrepLabel();
  prepSubmit.textContent = prepMode.value === "resume" ? "Creating draft…" : "Preparing questions…";
  prepStatus.textContent = "Working…";
  prepResult.classList.add("hidden");
  try {
    let sessionId = sessionStorage.getItem("carrevo_resume_session");
    if (!sessionId) {
      sessionId = crypto.randomUUID();
      sessionStorage.setItem("carrevo_resume_session", sessionId);
    }
    const response = await authFetch("/chat", {
      method: "POST",
      body: JSON.stringify({ message: prompt, session_id: sessionId }),
    });
    const data = await readApiJson(response);
    if (!response.ok) throw new Error(data.error || "Carrevo could not generate your guidance.");
    prepResult.textContent = data.reply || "No response was returned.";
    prepResult.classList.remove("hidden");
    prepStatus.textContent = data.mode === "ai"
      ? `Generated with ${data.model_used || "AI"}. Review and verify every personal detail.`
      : "Generated from Carrevo’s local guidance. Review and verify every personal detail.";
  } catch (error) {
    prepStatus.textContent = error.message || "Could not generate guidance.";
  } finally {
    prepBusy = false;
    prepSubmit.disabled = false;
    updatePrepLabel();
  }
});

updatePrepLabel();
