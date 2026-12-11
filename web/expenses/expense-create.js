const form = document.getElementById("expenseForm");
const message = document.getElementById("expenseMessage");
form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const button = form.querySelector("button[type=submit]");
    button.disabled = true;
    message.textContent = "Submitting expense...";
    try {
        const response = await fetch(form.action, {
            method: "POST", credentials: "same-origin",
            body: new URLSearchParams(new FormData(form))
        });
        if (response.status === 401) {
            window.location.href = "/web/init/login.html";
            return;
        }
        const data = await response.json();
        if (!response.ok || data.status !== "success") {
            throw new Error(data.message || "Unable to submit expense");
        }
        window.location.href = "/web/expenses.html";
    } catch (error) {
        message.textContent = error.message || "Unable to submit expense";
        button.disabled = false;
    }
});
