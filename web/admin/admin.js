const tableBody = document.getElementById("userTableBody");
const userCount = document.getElementById("userCount");
const message = document.getElementById("message");


// Retrieve users from the backend

async function loadUsers() {

    try {

        const response = await fetch(
            "/backend/users/list",
            { cache: "no-store", credentials: "same-origin" }
        );

        const data = await response.json();

        if (!response.ok) {
            message.textContent = data.message || "Unable to load users.";
            userCount.textContent = "Users not loaded";
            return;
        }

        if (!Array.isArray(data.users)) {
            throw new Error("Invalid user list received");
        }

        displayUsers(data.users);

    } catch (error) {

        message.textContent = "Error connecting to the backend.";

        userCount.textContent = "Users not loaded";

        console.error(error);

    }

}


// Display the users in the table

function displayUsers(users) {

    tableBody.innerHTML = "";

    users.forEach(function(user) {

        const row = document.createElement("tr");

        addCell(row, user.ID);
        addCell(row, user.Name);
        addCell(row, user.Username);
        addCell(row, user.Email);
        addCell(row, user.Department_ID);
        addCell(row, user.Type);


        // Account status

        const statusCell = document.createElement("td");
        const status = document.createElement("span");

        status.textContent = user.User_Status;

        if (user.User_Status === "enabled") {
            status.className = "status-enabled";
        } else if (user.User_Status === "disabled") {
            status.className = "status-disabled";
        }

        statusCell.appendChild(status);
        row.appendChild(statusCell);


        // Account controls

        const controls = document.createElement("td");

        const openLink = document.createElement("a");

        openLink.textContent = "Open";
        openLink.className = "action-link";

        openLink.href = "user.html?user_id="
            + encodeURIComponent(user.ID);

        const editLink = document.createElement("a");

        editLink.textContent = "Edit";
        editLink.className = "action-link";

        editLink.href = "user-edit.html?user_id="
            + encodeURIComponent(user.ID);

        controls.appendChild(openLink);
        controls.appendChild(editLink);

        row.appendChild(controls);

        tableBody.appendChild(row);

    });

    userCount.textContent = "Showing " + users.length + " users";

    message.textContent = "";

}


// Create an individual table cell

function addCell(row, value) {

    const cell = document.createElement("td");

    cell.textContent = value ?? "Not assigned";

    row.appendChild(cell);

}


// Load the users when the page opens

loadUsers();