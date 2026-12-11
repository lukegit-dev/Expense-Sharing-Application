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

initialiseForm();
