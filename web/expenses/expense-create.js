const form = document.getElementById("expenseForm");
const message = document.getElementById("expenseMessage");
form.addEventListener("submit", async (event) => { // https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Sending_forms_through_JavaScript
    event.preventDefault();
    const button = form.querySelector("button[type=submit]");
    button.disabled = true;
    message.textContent = "Submitting expense...";
    try {
        const response = await fetch(form.action, {
            method: "POST", credentials: "same-origin",
            body: new URLSearchParams(new FormData(form)) // https://developer.mozilla.org/en-US/docs/Web/API/FormData
        });
        if (response.status === 401) {
            window.location.href = "/web/init/login.html";
            return;
        }
        const data = await response.json();
        if (!response.ok || data.status !== "success") { // https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Control_flow_and_error_handling
            throw new Error(data.message || "Unable to submit expense");
        }
        window.location.href = "/web/expenses.html";
    } catch (error) {
        message.textContent = error.message || "Unable to submit expense";
        button.disabled = false;
    }
});
