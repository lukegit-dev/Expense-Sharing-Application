const form = document.getElementById("createUser");
const message = document.getElementById("message");
const createButton = document.getElementById("createButton");


// Submit new user information

form.addEventListener("submit", async function(event) {

    event.preventDefault();
    if (!managementContext) return;

    message.textContent = "Creating user...";

    createButton.disabled = true;

    const data = {

        name: document.getElementById("name").value,

        username: document.getElementById("username").value,

        email: document.getElementById("email").value,

        address: document.getElementById("address").value,

        department_id: document.getElementById("department").value,

        title: document.getElementById("title").value,

        type: document.getElementById("role").value,

        password: document.getElementById("password").value,

        user_status: document.getElementById("status").value

    };

    try {

        const response = await fetch("/backend/users/create", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(data)

        });

        const result = await response.json();

        if (response.ok && result.status === "success") {

            message.textContent = "User successfully created.";

            message.style.color = "green";

            form.reset();
            configureAccountForm();

        } else {

            message.textContent = result.message
                || "Unable to create user.";

            message.style.color = "red";

        }

    } catch (error) {

        message.textContent = "Error connecting to the backend.";

        message.style.color = "red";

        console.error(error);

    } finally {

        createButton.disabled = false;

    }

});

async function initialiseForm() {
    try {
        await loadManagementContext();
        configureAccountForm();
        form.hidden = false;
        document.getElementById("contextMessage").textContent = "";
    } catch (error) {
        document.getElementById("contextMessage").textContent = error.message;
    }
}

initialiseForm();
