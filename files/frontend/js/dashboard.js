const fallbackCandidates = [
  { id: "C01", name: "John", skills: ["Python", "FastAPI", "LLM", "LangChain", "RAG", "Docker"], experience_years: 2, projects: ["AI Chatbot", "Document QA System"], feedback: { communication: "Excellent", problem_solving: "Good", coding: "Excellent", leadership: "Average" }, overall_rating: 9 },
  { id: "C02", name: "Priya", skills: ["Python", "Machine Learning", "TensorFlow", "GenAI", "Data Science", "Scikit-learn"], experience_years: 3, projects: ["Fraud Detection Model", "Recommendation Engine"], feedback: { communication: "Good", problem_solving: "Excellent", coding: "Excellent", leadership: "Good" }, overall_rating: 9 },
  { id: "C03", name: "Arjun", skills: ["Java", "Spring Boot", "Microservices", "REST API", "MySQL"], experience_years: 4, projects: ["Payment Gateway Service", "Inventory Microservice"], feedback: { communication: "Good", problem_solving: "Good", coding: "Excellent", leadership: "Good" }, overall_rating: 8 },
  { id: "C05", name: "Rahul", skills: ["React", "Node.js", "MongoDB", "Express", "JavaScript"], experience_years: 3, projects: ["E-commerce Storefront", "Real-time Chat App"], feedback: { communication: "Excellent", problem_solving: "Good", coding: "Good", leadership: "Average" }, overall_rating: 8 },
  { id: "C07", name: "Karthik", skills: ["SQL", "Power BI", "Data Analyst", "Excel", "Tableau"], experience_years: 3, projects: ["Sales Dashboard", "Customer Churn Analysis"], feedback: { communication: "Good", problem_solving: "Good", coding: "Average", leadership: "Good" }, overall_rating: 8 },
  { id: "C09", name: "Vikram", skills: ["Docker", "Kubernetes", "DevOps", "AWS", "Jenkins", "CI/CD"], experience_years: 4, projects: ["CI/CD Pipeline Automation", "Multi-cluster K8s Setup"], feedback: { communication: "Good", problem_solving: "Excellent", coding: "Good", leadership: "Excellent" }, overall_rating: 9 },
  { id: "C10", name: "Anita", skills: ["Kubernetes", "Docker", "Terraform", "AWS", "DevOps"], experience_years: 2, projects: ["Infrastructure as Code Migration", "Auto-scaling Setup"], feedback: { communication: "Good", problem_solving: "Good", coding: "Good", leadership: "Average" }, overall_rating: 7 }
];

const fallbackCompanies = [
  { id: "COA", name: "Company A", role: "GenAI Developer", required_skills: ["Python", "Gen AI", "Machine Learning", "FastAPI", "LangChain", "RAG", "Docker"], min_experience: 2, min_communication: "Good" },
  { id: "COB", name: "Company B", role: "Java Backend Developer", required_skills: ["Java", "Spring Boot", "Microservices"], min_experience: 2, min_communication: "Good" },
  { id: "COC", name: "Company C", role: "Full Stack Developer", required_skills: ["React", "Node.js", "MongoDB"], min_experience: 2, min_communication: "Good" },
  { id: "COD", name: "Company D", role: "Data Analyst", required_skills: ["SQL", "Power BI", "Data Analyst"], min_experience: 2, min_communication: "Average" },
  { id: "COE", name: "Company E", role: "DevOps Engineer", required_skills: ["DevOps", "Docker", "Kubernetes"], min_experience: 2, min_communication: "Average" }
];

const skillAliases = {
  "genai": "genai",
  "gen ai": "genai",
  "generative ai": "genai",
  "llm": "genai",
  "large language model": "genai",
  "spring": "spring boot",
  "springboot": "spring boot",
  "node": "node.js",
  "nodejs": "node.js",
  "k8s": "kubernetes"
};

const ratingOrder = { Average: 1, Good: 2, Excellent: 3 };
let candidates = [];
let companies = [];
let latestResults = [];
let selectedResult = null;
let history = [];

function cleanText(value) {
  return String(value || "").toLowerCase().replace(/[^a-z0-9+.\s]/g, " ").replace(/\s+/g, " ").trim();
}

function normalizeSkill(skill) {
  const cleaned = cleanText(skill).replace("+", "plus");
  const compact = cleaned.replace(/\s/g, "");
  return skillAliases[cleaned] || skillAliases[compact] || cleaned;
}

function skillVocabulary() {
  const skills = new Set();
  companies.forEach((company) => company.required_skills.forEach((skill) => skills.add(skill)));
  candidates.forEach((candidate) => candidate.skills.forEach((skill) => skills.add(skill)));
  return Array.from(skills).sort();
}

function extractRequirements(prompt) {
  const lower = prompt.toLowerCase();
  const skills = skillVocabulary().filter((skill) => lower.includes(skill.toLowerCase()));
  const expMatch = prompt.match(/(\d+)\+?\s*year/i);
  const roleMatch = prompt.match(/for (?:our |a |the )?([A-Za-z0-9 /+.]+?) role/i);
  let communication = null;
  ["Excellent", "Good", "Average"].forEach((level) => {
    if (lower.includes(level.toLowerCase())) communication = level;
  });
  if (!communication && lower.includes("communication")) communication = "Good";

  return {
    role: roleMatch ? formatRole(roleMatch[1]) : "Custom Role",
    skills,
    experience: expMatch ? Number(expMatch[1]) : 0,
    communication
  };
}

function formatRole(role) {
  return role.split(/\s+/).map((word) => {
    const key = word.toLowerCase();
    if (key === "genai") return "GenAI";
    if (key === "ai") return "AI";
    if (key === "api") return "API";
    return word.charAt(0).toUpperCase() + word.slice(1).toLowerCase();
  }).join(" ");
}

function companyRequirements(company) {
  return {
    role: company.role,
    skills: company.required_skills,
    experience: company.min_experience,
    communication: company.min_communication
  };
}

function matchSkills(candidate, requirements) {
  const candidateSkills = new Map(candidate.skills.map((skill) => [normalizeSkill(skill), skill]));
  const matched = [];
  const missing = [];
  requirements.skills.forEach((skill) => {
    if (candidateSkills.has(normalizeSkill(skill))) matched.push(skill);
    else missing.push(skill);
  });
  const coverage = requirements.skills.length ? matched.length / requirements.skills.length : 1;
  return { matched, missing, coverage };
}

function textSimilarity(candidate, requirements) {
  const candidateText = cleanText([...candidate.skills, ...candidate.projects, candidate.feedback.communication, candidate.feedback.problem_solving].join(" "));
  const terms = requirements.skills.map(normalizeSkill);
  if (!terms.length) return 0;
  const hits = terms.filter((term) => candidateText.includes(term) || candidate.skills.some((skill) => normalizeSkill(skill) === term));
  return Math.min(0.92, hits.length / terms.length + candidate.overall_rating / 100);
}

function fitLabel(coverage, similarity) {
  if (coverage === 1 && similarity >= 0.35) return "Strong Fit";
  if (coverage >= 0.75 && similarity >= 0.45) return "Strong Fit";
  if (coverage >= 0.5) return "Good Fit";
  if (coverage >= 0.3) return "Partial Fit";
  return "Weak Fit";
}

function runRecommendation(requirements) {
  const requiredSkillCount = requirements.skills.length;
  const minimumSkillMatches = Math.min(2, requiredSkillCount);

  return candidates.map((candidate) => {
    const skillMatch = matchSkills(candidate, requirements);
    const similarity = textSimilarity(candidate, requirements);
    const score = 0.45 * similarity + 0.35 * skillMatch.coverage + 0.2 * (candidate.overall_rating / 10);
    const reasons = [];

    if (requirements.experience && candidate.experience_years < requirements.experience) {
      reasons.push(`Experience ${candidate.experience_years}y < required ${requirements.experience}y`);
    }
    if (requirements.communication && ratingOrder[candidate.feedback.communication] < ratingOrder[requirements.communication]) {
      reasons.push(`Communication ${candidate.feedback.communication} below ${requirements.communication}`);
    }
    if (skillMatch.matched.length < minimumSkillMatches || skillMatch.coverage < 0.3) {
      reasons.push(`Only ${skillMatch.matched.length}/${requiredSkillCount} required skills matched`);
    }

    return {
      candidate,
      requirements,
      matched: skillMatch.matched,
      missing: skillMatch.missing,
      coverage: skillMatch.coverage,
      similarity,
      score,
      fit: fitLabel(skillMatch.coverage, similarity),
      eligible: reasons.length === 0,
      reasons
    };
  }).sort((a, b) => b.score - a.score);
}

function runMatch() {
  const prompt = document.querySelector("#prompt").value;
  const requirements = extractRequirements(prompt);
  latestResults = runRecommendation(requirements);
  const eligible = latestResults.filter((result) => result.eligible);
  selectedResult = eligible[0] || latestResults[0] || null;
  history.unshift({
    role: requirements.role,
    skills: requirements.skills.length,
    best: selectedResult ? selectedResult.candidate.name : "No match",
    time: new Date().toLocaleTimeString()
  });
  renderAll();
}

function renderAll() {
  renderResults();
  renderDetail();
  renderKpis();
  renderChart();
  renderHistory();
  renderChatIntro();
}

function renderResults() {
  const filter = document.querySelector("#fit-filter").value;
  const target = document.querySelector("#result-list");
  const rows = latestResults.filter((result) => result.eligible && (filter === "all" || result.fit === filter));

  target.innerHTML = rows.map((result) => {
    const candidate = result.candidate;
    const isSelected = selectedResult && selectedResult.candidate.id === candidate.id;
    return `
      <button class="candidate-row ${isSelected ? "selected" : ""}" data-id="${candidate.id}">
        <span><strong>${candidate.name}</strong><small>${candidate.experience_years} yrs | ${candidate.projects[0]}</small></span>
        <span class="fit ${fitClass(result.fit)}">${result.fit}</span>
        <span>${result.score.toFixed(3)}<div class="score-bar"><span style="width:${Math.round(result.score * 100)}%"></span></div></span>
        <span>${result.matched.length}/${result.matched.length + result.missing.length}</span>
        <span>${candidate.overall_rating}/10</span>
      </button>
    `;
  }).join("") || `<div class="empty-state">No candidates match this filter.</div>`;

  target.querySelectorAll(".candidate-row").forEach((row) => {
    row.addEventListener("click", () => {
      selectedResult = latestResults.find((result) => result.candidate.id === row.dataset.id);
      renderAll();
    });
  });
}

function fitClass(fit) {
  if (fit.startsWith("Strong")) return "strong";
  if (fit.startsWith("Good")) return "good";
  if (fit.startsWith("Partial")) return "partial";
  return "weak";
}

function renderDetail() {
  const target = document.querySelector("#candidate-detail");
  const idTarget = document.querySelector("#selected-id");
  if (!selectedResult) {
    idTarget.textContent = "Select a row";
    target.className = "empty-state";
    target.textContent = "Run a match and select a candidate.";
    return;
  }

  const { candidate, matched, missing, requirements } = selectedResult;
  idTarget.textContent = candidate.id;
  target.className = "profile";
  target.innerHTML = `
    <div class="profile-head">
      <div>
        <h4>${candidate.name}</h4>
        <p>${candidate.experience_years} years experience | Rating ${candidate.overall_rating}/10</p>
      </div>
      <div class="avatar">${candidate.name.slice(0, 2).toUpperCase()}</div>
    </div>
    <p>${candidate.name} is a ${selectedResult.fit.toLowerCase()} for ${requirements.role}. Matched ${matched.length}/${matched.length + missing.length} required skills with ${candidate.feedback.communication.toLowerCase()} communication and ${candidate.feedback.problem_solving.toLowerCase()} problem-solving.</p>
    <div>
      <strong>Matched Skills</strong>
      <div class="chips">${matched.map((skill) => `<span class="chip match">${skill}</span>`).join("") || "<span class='chip'>None</span>"}</div>
    </div>
    <div>
      <strong>Skill Gaps</strong>
      <div class="chips">${missing.map((skill) => `<span class="chip missing">${skill}</span>`).join("") || "<span class='chip match'>No major gaps</span>"}</div>
    </div>
    <div>
      <strong>Projects</strong>
      <p>${candidate.projects.join(", ")}</p>
    </div>
  `;
}

function renderKpis() {
  const eligible = latestResults.filter((result) => result.eligible);
  const filtered = latestResults.length - eligible.length;
  const best = eligible[0] ? eligible[0].score : 0;
  const avgSkill = eligible.length ? eligible.reduce((sum, result) => sum + result.coverage, 0) / eligible.length : 0;
  document.querySelector("#eligible-count").textContent = eligible.length;
  document.querySelector("#filtered-count").textContent = filtered;
  document.querySelector("#best-score").textContent = best.toFixed(3);
  document.querySelector("#avg-skill").textContent = `${Math.round(avgSkill * 100)}%`;
}

function renderChart() {
  const canvas = document.querySelector("#skill-chart");
  const ctx = canvas.getContext("2d");
  const result = selectedResult;
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  ctx.fillStyle = "#fbfcfd";
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  if (!result) return;
  const skills = [...result.matched, ...result.missing].slice(0, 8);
  document.querySelector("#skill-count").textContent = `${skills.length} skills`;
  const barHeight = 20;
  const gap = 10;
  const startY = 28;

  skills.forEach((skill, index) => {
    const matched = result.matched.includes(skill);
    const y = startY + index * (barHeight + gap);
    const value = matched ? 0.95 : 0.28;
    ctx.fillStyle = "#172026";
    ctx.font = "13px Arial";
    ctx.fillText(skill, 18, y + 15);
    ctx.fillStyle = "#e5eaf0";
    ctx.fillRect(150, y, 230, barHeight);
    ctx.fillStyle = matched ? "#0f766e" : "#b45309";
    ctx.fillRect(150, y, 230 * value, barHeight);
    ctx.fillStyle = "#ffffff";
    ctx.font = "12px Arial";
    ctx.fillText(matched ? "Matched" : "Gap", 160, y + 14);
  });
}

function renderChatIntro() {
  const log = document.querySelector("#chat-log");
  if (log.dataset.ready) return;
  log.dataset.ready = "true";
  log.innerHTML = `
    <div class="message ai">Run a match, then ask for interview questions, skill gaps, or an outreach email.</div>
  `;
}

function askAi() {
  const input = document.querySelector("#chat-question");
  const question = input.value.trim();
  if (!question) return;
  const log = document.querySelector("#chat-log");
  const answer = generateAnswer(question);
  log.insertAdjacentHTML("beforeend", `<div class="message user">${escapeHtml(question)}</div>`);
  log.insertAdjacentHTML("beforeend", `<div class="message ai">${answer}</div>`);
  input.value = "";
  log.scrollTop = log.scrollHeight;
}

function generateAnswer(question) {
  if (!selectedResult) return "Run a recommendation first so I can answer using a selected candidate.";
  const candidate = selectedResult.candidate;
  const lower = question.toLowerCase();
  if (lower.includes("email")) {
    return `Subject: ${selectedResult.requirements.role} opportunity<br><br>Hi ${candidate.name}, your experience with ${selectedResult.matched.join(", ")} looks aligned with our ${selectedResult.requirements.role} role. I would like to schedule a short discussion this week.`;
  }
  if (lower.includes("question") || lower.includes("interview")) {
    return `Suggested questions: 1. Explain one project using ${selectedResult.matched[0] || "your core skill"}. 2. How would you handle ${selectedResult.missing[0] || "production scaling"}? 3. Describe a debugging challenge from ${candidate.projects[0]}.`;
  }
  return `${candidate.name}'s main strengths are ${selectedResult.matched.join(", ") || "overall interview quality"}. Main gaps: ${selectedResult.missing.join(", ") || "no major gaps"}.`;
}

function renderHistory() {
  document.querySelector("#history-count").textContent = `${history.length} runs`;
  document.querySelector("#history-list").innerHTML = history.slice(0, 5).map((item) => `
    <div class="history-item">
      <strong>${item.role}</strong>
      <span>${item.skills} skills | Best: ${item.best} | ${item.time}</span>
    </div>
  `).join("");
}

function downloadReport() {
  const eligible = latestResults.filter((result) => result.eligible);
  const lines = eligible.map((result, index) => {
    return `${index + 1}. ${result.candidate.name} - ${result.fit} - score ${result.score.toFixed(3)} - skills ${result.matched.length}/${result.matched.length + result.missing.length}`;
  });
  const blob = new Blob([`Recruitment AI Report\n\n${lines.join("\n")}`], { type: "text/plain" });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = "recommendation-report.txt";
  link.click();
  URL.revokeObjectURL(url);
}

function escapeHtml(value) {
  return value.replace(/[&<>"']/g, (char) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#039;" }[char]));
}

async function loadData() {
  try {
    const [candidateResponse, jdResponse] = await Promise.all([
      fetch("/api/data/candidates"),
      fetch("/api/job-descriptions")
    ]);
    
    const apiCandidates = await candidateResponse.json();
    if (apiCandidates && apiCandidates.length > 0) {
      candidates = apiCandidates;
    } else {
      candidates = fallbackCandidates;
    }
    
    const jds = await jdResponse.json();
    if (jds && jds.length > 0) {
      companies = jds.map(jd => ({
        id: jd.id,
        name: jd.company_id || "Company",
        role: jd.role,
        required_skills: jd.required_skills,
        min_experience: jd.min_experience,
        min_communication: jd.min_communication
      }));
    } else {
      companies = fallbackCompanies;
    }
  } catch (_error) {
    candidates = fallbackCandidates;
    companies = fallbackCompanies;
  }

  const select = document.querySelector("#company-select");
  select.innerHTML = companies.map((company) => `<option value="${company.id}">${company.name} - ${company.role}</option>`).join("");
  document.querySelector("#load-company").addEventListener("click", () => {
    const company = companies.find((item) => item.id === select.value);
    const requirements = companyRequirements(company);
    document.querySelector("#prompt").value = `Recommend candidates for our ${requirements.role} role. We need ${requirements.skills.join(", ")} and ${requirements.communication.toLowerCase()} communication skills. Experience should be at least ${requirements.experience} years.`;
    runMatch();
  });
  runMatch();
}

async function uploadResume() {
  const fileInput = document.querySelector("#resume-upload");
  const statusSpan = document.querySelector("#resume-status");
  
  if (!fileInput.files || fileInput.files.length === 0) {
    statusSpan.textContent = "Please select a file";
    statusSpan.className = "error";
    return;
  }

  const file = fileInput.files[0];
  const formData = new FormData();
  formData.append("file", file);

  statusSpan.textContent = "Uploading...";
  statusSpan.className = "";

  try {
    const response = await fetch("/api/upload/resume", {
      method: "POST",
      body: formData
    });

    const result = await response.json();
    
    if (result.success) {
      statusSpan.textContent = `✓ ${result.name} uploaded successfully (${result.skills.length} skills detected)`;
      statusSpan.className = "success";
      fileInput.value = "";
      
      // Reload candidates
      await loadData();
    } else {
      throw new Error(result.detail || "Upload failed");
    }
  } catch (error) {
    statusSpan.textContent = `✗ Error: ${error.message}`;
    statusSpan.className = "error";
  }
}

async function uploadJD() {
  const fileInput = document.querySelector("#jd-upload");
  const companyInput = document.querySelector("#jd-company");
  const statusSpan = document.querySelector("#jd-status");
  
  const companyName = companyInput.value.trim() || "Default Company";

  const formData = new FormData();
  
  if (fileInput.files && fileInput.files.length > 0) {
    formData.append("file", fileInput.files[0]);
  }
  
  formData.append("company_name", companyName);

  statusSpan.textContent = "Uploading...";
  statusSpan.className = "";

  try {
    const response = await fetch("/api/upload/jd", {
      method: "POST",
      body: formData
    });

    const result = await response.json();
    
    if (result.success) {
      statusSpan.textContent = `✓ ${result.role} uploaded successfully (${result.skills.length} skills detected)`;
      statusSpan.className = "success";
      fileInput.value = "";
      companyInput.value = "";
      
      // Reload JDs
      await loadData();
    } else {
      throw new Error(result.detail || "Upload failed");
    }
  } catch (error) {
    statusSpan.textContent = `✗ Error: ${error.message}`;
    statusSpan.className = "error";
  }
}

document.querySelector("#run-match").addEventListener("click", runMatch);
document.querySelector("#fit-filter").addEventListener("change", renderResults);
document.querySelector("#ask-ai").addEventListener("click", askAi);
document.querySelector("#chat-question").addEventListener("keydown", (event) => {
  if (event.key === "Enter") askAi();
});
document.querySelector("#download-report").addEventListener("click", downloadReport);
document.querySelector("#upload-resume").addEventListener("click", uploadResume);
document.querySelector("#upload-jd").addEventListener("click", uploadJD);

loadData();
