// Get the selected user ID

const params = new URLSearchParams(window.location.search);
const userID = params.get("user_id");

const message = document.getElementById("message");
const statusButton = document.getElementById("statusButton");
const deleteButton = document.getElementById("deleteButton");

let currentUser;


// Retrieve the selected user

async function loadUser() {

    if (!userID) {

        message.textContent = "No user has been selected.";

        document.getElementById("userName").textContent = "User Details";

        return;

    }

    try {

        await loadManagementContext();
        const response = await fetch(
            "/backend/users/get?user_id="
            + encodeURIComponent(userID),
            { cache: "no-store" }
        );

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

        currentUser = data.user;

        displayUser(currentUser);

    } catch (error) {

        message.textContent = "Unable to connect to the backend.";

        console.error(error);

    }

}


// Display user information

function displayUser(user) {

    document.getElementById("userName").textContent = user.Name;

    document.getElementById("userId").textContent = user.ID;

    document.getElementById("fullName").textContent = user.Name;

    document.getElementById("username").textContent = user.Username;

    document.getElementById("email").textContent = user.Email;

    document.getElementById("address").textContent =
        user.Address || "Not provided";

    document.getElementById("department").textContent =
        departmentName(user.Department_ID);

    document.getElementById("jobTitle").textContent =
        user.Title || "Not provided";

    document.getElementById("accountType").textContent =
        user.Type;


    // Display the current account status

    const status = document.getElementById("accountStatus");

    status.textContent = user.User_Status;

    if (user.User_Status === "enabled") {

        status.className = "status-enabled";

        statusButton.textContent = "Disable Account";

    } else {

        status.className = "status-disabled";

        statusButton.textContent = "Enable Account";

    }


    // Set account management links

    document.getElementById("editLink").href =
        "user-edit.html?user_id=" + encodeURIComponent(user.ID);

    document.getElementById("resetLink").href =
        "user-edit.html?user_id=" + encodeURIComponent(user.ID)
        + "#password";

    const editable = canEditUser(user);
    const ownAccount = user.ID === managementContext.actor.ID;
    document.getElementById("editLink").style.display = editable ? "" : "none"; // https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Conditional_operator
    document.getElementById("resetLink").style.display = editable ? "" : "none";
    statusButton.style.display = editable && !ownAccount ? "" : "none";
    document.getElementById("removalSection").style.display = isAdmin() && !ownAccount ? "" : "none";
    document.getElementById("userDetails").hidden = false;

    document.title = user.Name + " - User Details";

}


// Enable or disable the selected account

statusButton.addEventListener("click", async function() { // https://www.w3schools.com/js/js_async_promises.asp

    if (!currentUser) {
        return;
    }

    let newStatus;

    if (currentUser.User_Status === "enabled") {

        newStatus = "disabled";

    } else {

        newStatus = "enabled";

    }

    const confirmed = confirm(
        "Change the account status to " + newStatus + "?"
    );

    if (!confirmed) {
        return;
    }

    const data = {

        user_id: currentUser.ID,
        name: currentUser.Name,
        username: currentUser.Username,
        email: currentUser.Email,
        address: currentUser.Address,
        department_id: currentUser.Department_ID,
        title: currentUser.Title,
        title_m: currentUser.Title_M,
        type: currentUser.Type,
        user_status: newStatus

    };

    statusButton.disabled = true;
    deleteButton.disabled = true;

    try {

        const response = await fetch("/backend/users/update", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(data)

        });

        if (response.status === 401) {

            window.location.href = "/web/init/login.html";
            return;

        }

        const result = await response.json();

        if (response.ok && result.status === "success") {

            message.textContent = "Account status successfully changed.";

            message.style.color = "green";

            await loadUser();

        } else {

            message.textContent = result.message
                || "Unable to change account status.";

            message.style.color = "red";

        }

    } catch (error) {

        message.textContent = "Error updating account.";

        message.style.color = "red";

        console.error(error);

    } finally {

        statusButton.disabled = false;
        deleteButton.disabled = false;

    }

});


// Delete the selected account

deleteButton.addEventListener("click", async function() {

    if (!currentUser) {
        return;
    }

    const confirmed = confirm(
        "Are you sure you want to delete "
        + currentUser.Name + "?"
    );

    if (!confirmed) {
        return;
    }

    deleteButton.disabled = true;
    statusButton.disabled = true;

    try {

        const response = await fetch("/backend/users/delete", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                user_id: currentUser.ID
            })

        });

        if (response.status === 401) {

            window.location.href = "/web/init/login.html";
            return;

        }

        const result = await response.json();

        if (response.ok && result.status === "success") {

            alert("User successfully deleted.");

            window.location.href = "users.html";

        } else {

            message.textContent = result.message
                || "Unable to delete user.";

            message.style.color = "red";

        }

    } catch (error) {

        message.textContent = "Error deleting account.";

        message.style.color = "red";

        console.error(error);

    } finally {

        deleteButton.disabled = false;
        statusButton.disabled = false;

    }

});


// Load the selected account

loadUser();