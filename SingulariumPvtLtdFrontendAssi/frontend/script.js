let localTasks = [];

function addTask() {
  const title = document.getElementById("title").value;
  const due_date = document.getElementById("due_date").value;
  const estimated_hours = Number(document.getElementById("estimated_hours").value);
  const importance = Number(document.getElementById("importance").value);
  const depsRaw = document.getElementById("dependencies").value;

  if (!title || !due_date || !estimated_hours || !importance) {
    alert("Fill all fields");
    return;
  }

  const dependencies = depsRaw
    ? depsRaw.split(",").map(x => x.trim())
    : [];

  localTasks.push({
    title,
    due_date,
    estimated_hours,
    importance,
    dependencies
  });

  alert("Task Added");
}

async function analyzeTasks() {
  const jsonText = document.getElementById("jsonInput").value.trim();
  const strategy = document.getElementById("strategy").value;

  let payloadTasks = localTasks;

  if (jsonText) {
    try {
      payloadTasks = JSON.parse(jsonText);
    } catch (e) {
      alert("Invalid JSON");
      return;
    }
  }

  const response = await fetch("http://127.0.0.1:8000/api/tasks/analyze/", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      strategy,
      tasks: payloadTasks
    })
  });

  const data = await response.json();
  displayResults(data.tasks);
}

function displayResults(tasks) {
  const tbody = document.getElementById("output");
  tbody.innerHTML = "";

  tasks.forEach(task => {
    let cls = "low";
    if (task.score >= 1.2) cls = "high";
    else if (task.score >= 0.8) cls = "medium";

    tbody.innerHTML += `
      <tr class="${cls}">
        <td>${task.title}</td>
        <td>${task.due_date}</td>
        <td>${task.estimated_hours}</td>
        <td>${task.importance}</td>
        <td>${task.score}</td>
        <td>${task.explanation}</td>
      </tr>
    `;
  });
}
