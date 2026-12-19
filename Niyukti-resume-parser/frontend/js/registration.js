(() => {
  const form = document.getElementById("registration-form");
  const yearSelect = document.getElementById("graduation-year");
  const message = document.getElementById("form-message");
  const button = document.getElementById("register-btn");
  const currentYear = new Date().getFullYear();
  for (let year = currentYear; year <= currentYear + 9; year += 1) {
    const option = document.createElement("option"); option.value = String(year); option.textContent = String(year); yearSelect.appendChild(option);
  }
  form.addEventListener("submit", async (event) => {
    event.preventDefault(); message.textContent = ""; message.className = "form-message";
    const raw = Object.fromEntries(new FormData(form).entries());
    const payload = { ...raw, graduation_year: Number(raw.graduation_year), cgpa: Number(raw.cgpa), backlogs: Number(raw.backlogs) };
    button.disabled = true; button.textContent = "Saving registration...";
    try {
      const response = await fetch("/api/student/register", { method: "POST", headers: { "Content-Type": "application/json" }, credentials: "same-origin", body: JSON.stringify(payload) });
      const result = await response.json().catch(() => ({}));
      if (!response.ok) throw new Error(result.detail || "Registration failed. Please check your details.");
      message.textContent = "Registration successful. Redirecting to resume upload..."; message.classList.add("success");
      window.location.href = "/resume-parser";
    } catch (error) {
      message.textContent = error.message; message.classList.add("error");
      button.disabled = false; button.innerHTML = 'Continue to Resume Upload <span>→</span>';
    }
  });
})();
