// Get the selected user ID from the URL

const params = new URLSearchParams(window.location.search); // https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams
const userID = params.get("user_id");

const form = document.getElementById("editUser");
const message = document.getElementById("message");
const saveMessage = document.getElementById("saveMessage");
const saveButton = document.getElementById("saveButton");

let originalUser;


// Retrieve the selected user

async function loadUser() {

    if (!userID) {
        message.textContent = "No user has been selected.";
        return;
    }

    try {

        await loadManagementContext();
        const response = await fetch(
            "/backend/users/get?user_id="
            + encodeURIComponent(userID),
            { cache: "no-store" }
        );

        // Redirect if the current session is no longer valid

        if (response.status === 401) {

            window.location.href = "/web/init/login.html";
            return;

        }

        const data = await response.json();

        if (!response.ok) {

            message.textContent = data.message
                || "Unable to retrieve user.";

            return;

        }

        originalUser = data.user;

        if (!canEditUser(originalUser)) {
            form.hidden = true;
            message.textContent = "You cannot edit this account.";
            return;
        }
        configureAccountForm();
        populateForm(originalUser);

    } catch (error) {

        message.textContent = "Error connecting to the backend.";

        console.error(error);

    }

}


// Populate the editing form

function populateForm(user) {

    document.getElementById("userId").value = user.ID;

    document.getElementById("name").value = user.Name;

    document.getElementById("username").value = user.Username;

    document.getElementById("email").value = user.Email;

    document.getElementById("address").value = user.Address || "";

    const department = document.getElementById("department");

    const departmentID = String(user.Department_ID ?? ""); // https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Nullish_coalescing

    department.value = departmentID;

    // Preserve departments missing from the current dropdown

    if (departmentID && department.value !== departmentID) { // https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Expressions_and_operators

        const option = document.createElement("option");

        option.value = departmentID;
        option.textContent = "Department " + departmentID;

        department.appendChild(option);
        department.value = departmentID;

    }

    document.getElementById("title").value = user.Title || "";

    document.getElementById("role").value = user.Type;

    document.getElementById("status").value = user.User_Status;
    if (user.ID === managementContext.actor.ID) {
        document.getElementById("role").disabled = true;
        document.getElementById("status").disabled = true;
    }

    document.getElementById("pageTitle").textContent =
        "Edit User - " + user.Name;

    document.getElementById("cancelLink").href =
        "user.html?user_id=" + encodeURIComponent(user.ID);

    document.title = "Edit User - " + user.Name;

    form.hidden = false;

    message.textContent = "";

}


// Save account changes

form.addEventListener("submit", async function(event) { // https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Sending_forms_through_JavaScript

    event.preventDefault();
    if (!originalUser || !managementContext || !canEditUser(originalUser)) return; // https://www.lucaspaganini.com/academy/early-returns-code-patterns-in-javascript/

    const data = {

        user_id: originalUser.ID,

        name: document.getElementById("name").value.trim(),

        username: document.getElementById("username").value.trim(),

        email: document.getElementById("email").value.trim(),

        address: document.getElementById("address").value,

        department_id: document.getElementById("department").value,

        title: document.getElementById("title").value,

        title_m: originalUser.Title_M,

        type: document.getElementById("role").value,

        user_status: document.getElementById("status").value,

        password: document.getElementById("password").value

    };

    if (!data.name || !data.username || !data.email) {

        saveMessage.textContent = "Please complete all required fields.";
        saveMessage.style.color = "red";

        return;

    }

    saveButton.disabled = true;

    saveMessage.textContent = "Saving changes...";
    saveMessage.style.color = "#333";

    try {

        const response = await fetch("/backend/users/update", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(data)

        });

        // Check whether the session has expired

        if (response.status === 401) {

            window.location.href = "/web/init/login.html";
            return;

        }

        const result = await response.json();

        if (response.ok && result.status === "success") {

            saveMessage.textContent = "Account successfully updated.";

            saveMessage.style.color = "green";

            document.getElementById("password").value = "";

            await loadUser();

        } else {

            saveMessage.textContent = result.message
                || "Unable to update user.";

            saveMessage.style.color = "red";

        }

    } catch (error) {

        saveMessage.textContent = "Error connecting to the backend.";

        saveMessage.style.color = "red";

        console.error(error);

    } finally { // https://www.w3schools.com/js/js_async_debug.asp

        saveButton.disabled = false;

    }

});


// Load the selected account

loadUser();