const form = document.getElementById("createBudget");
const message = document.getElementById("message");
const contextMessage = document.getElementById("contextMessage");
const createButton = document.getElementById("createButton");

async function initialiseForm() {
    try {
        const response = await fetch("/backend/budgets/context");
        if (response.status === 401) {
            window.location.href = "/web/init/login.html";
            return;
        }
        const context = await response.json();
        if (!response.ok || context.role !== "admin") {
            contextMessage.textContent = context.message || "Administrator access required";
            return;
        }
        const department = document.getElementById("department");
        for (const item of context.departments) {
            department.add(new Option(item.Name, item.ID));
        }
        contextMessage.textContent = "";
        form.hidden = false;
    } catch (error) {
        contextMessage.textContent = "Unable to load departments.";
        console.error(error);
    }
}

form.addEventListener("submit", async function(event) {
    event.preventDefault();
    createButton.disabled = true;
    message.textContent = "Creating budget...";

    const data = Object.fromEntries(new FormData(form));
    data.name = data.name.trim();

    try {
        const response = await fetch("/backend/budgets/create", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data)
        });
        if (response.status === 401) {
            window.location.href = "/web/init/login.html";
            return;
        }
        const result = await response.json();
        if (response.ok && result.status === "success") {
            window.location.href = "/web/budgets.html";
            return;
        }
        message.textContent = result.message || "Unable to create budget.";
    } catch (error) {
        message.textContent = "Unable to connect to the backend.";
        console.error(error);
    } finally {
        createButton.disabled = false;
    }
});

initialiseForm();
