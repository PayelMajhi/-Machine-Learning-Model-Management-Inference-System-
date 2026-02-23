let selectedModel = "ridge";

// Load available models
fetch("http://localhost:5000/models")
  .then(res => res.json())
  .then(data => {
    const list = document.getElementById("modelList");
    data.available_models.forEach(model => {
      const li = document.createElement("li");
      li.innerText = model;
      li.onclick = () => {
        selectedModel = model;
        alert("Selected model: " + model);
      };
      list.appendChild(li);
    });
  });

// Prediction
function predict() {
  const payload = {
    model: selectedModel,
    protein: Number(document.getElementById("protein").value),
    fat: Number(document.getElementById("fat").value),
    carbs: Number(document.getElementById("carbs").value),
    fiber: Number(document.getElementById("fiber").value)
  };

  fetch("http://localhost:5000/predict", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  })
    .then(res => res.json())
    .then(data => {
      document.getElementById("result").innerText =
        "Predicted Calories: " + data.predicted_energy_kcal;
    });
}

// Sidebar toggle
function toggleSidebar() {
  document.getElementById("sidebar").classList.toggle("collapsed");
}

// Section switcher
function showSection(id) {
  document.querySelectorAll(".section").forEach(s => s.classList.remove("active"));
  document.getElementById(id).classList.add("active");
}
