// Store users retrieved from the database

let allUsers = [];
let filteredUsers = [];

let currentPage = 1;

const usersPerPage = 10;

const tableBody = document.getElementById("userTableBody");
const message = document.getElementById("message");

const search = document.getElementById("search");
const roleFilter = document.getElementById("roleFilter");
const statusFilter = document.getElementById("statusFilter");
const departmentFilter = document.getElementById("departmentFilter");


// Retrieve users from the backend

async function loadUsers() {

    try {

        await loadManagementContext();

        const response = await fetch("/backend/users/list", { // https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch
            cache: "no-store"
        });

        if (response.status === 401) {

            window.location.href = "/web/init/login.html";
            return;

        }

        const data = await response.json();

        if (!response.ok) {

            message.textContent = data.message
                || "Unable to retrieve users.";

            return;

        }

        allUsers = data.users;

        populateDepartments();

        filterUsers();

        message.textContent = "";

    } catch (error) {

        message.textContent = "Unable to connect to the backend.";

        console.error(error);

    }

}


// Populate the department filter

function populateDepartments() {
    departmentFilter.replaceChildren();
    departmentFilter.add(new Option("All Departments", ""));
    if (isAdmin()) departmentFilter.add(new Option("Not Assigned", "unassigned"));
    for (const department of managementContext.departments) {
        departmentFilter.add(new Option(department.Name, department.ID));
    }
}


// Apply search and filters

function filterUsers() {

    const searchTerm = search.value.trim().toLowerCase();

    const selectedRole = roleFilter.value;

    const selectedStatus = statusFilter.value;

    const selectedDepartment = departmentFilter.value;

    filteredUsers = allUsers.filter(function(user) { // https://www.w3schools.com/jsref/jsref_filter.asp

        const matchesSearch =

            String(user.ID).includes(searchTerm) ||

            String(user.Name || "")
                .toLowerCase().includes(searchTerm) ||

            String(user.Username || "")
                .toLowerCase().includes(searchTerm) ||

            String(user.Email || "")
                .toLowerCase().includes(searchTerm);

        const matchesRole =

            selectedRole === "" ||
            user.Type === selectedRole;

        const matchesStatus =

            selectedStatus === "" ||
            user.User_Status === selectedStatus;

        let matchesDepartment;

        if (selectedDepartment === "") {

            matchesDepartment = true;

        } else if (selectedDepartment === "unassigned") {

            matchesDepartment =
                user.Department_ID === null ||
                user.Department_ID === undefined ||
                user.Department_ID === "";

        } else {

            matchesDepartment =
                String(user.Department_ID) === selectedDepartment;

        }

        return matchesSearch &&
               matchesRole &&
               matchesStatus &&
               matchesDepartment;

    });

    currentPage = 1;

    displayUsers();

}


// Create a table cell

function createCell(value) {

    const cell = document.createElement("td");

    cell.textContent = value ?? "Not provided"; // https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Nullish_coalescing

    return cell;

}


// Display the selected page of users

function displayUsers() {

    tableBody.innerHTML = "";

    const startIndex = (currentPage - 1) * usersPerPage;

    const endIndex = startIndex + usersPerPage;

    const pageUsers = filteredUsers.slice(startIndex, endIndex); // https://www.w3schools.com/jsref/jsref_slice_array.asp

    for (const user of pageUsers) {

        const row = document.createElement("tr");

        row.appendChild(createCell(user.ID));

        row.appendChild(createCell(user.Name));

        row.appendChild(createCell(user.Username));

        row.appendChild(createCell(user.Email));

        row.appendChild(
            createCell(departmentName(user.Department_ID))
        );

        row.appendChild(createCell(user.Type));


        // Create the account status badge

        const statusCell = document.createElement("td");

        const statusBadge = document.createElement("span");

        statusBadge.textContent = user.User_Status;

        if (user.User_Status === "enabled") {

            statusBadge.className = "status-enabled";

        } else {

            statusBadge.className = "status-disabled";

        }

        statusCell.appendChild(statusBadge);

        row.appendChild(statusCell);


        // Account management links

        const actions = document.createElement("td");

        const openLink = document.createElement("a");

        openLink.textContent = "Open";

        openLink.className = "action-link";

        openLink.href =
            "user.html?user_id=" + encodeURIComponent(user.ID); // https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/encodeURIComponent

        const editLink = document.createElement("a");

        editLink.textContent = "Edit";

        editLink.className = "action-link";

        editLink.href =
            "user-edit.html?user_id=" + encodeURIComponent(user.ID);

        actions.appendChild(openLink);

        actions.appendChild(document.createTextNode(" "));

        if (canEditUser(user)) actions.appendChild(editLink);

        row.appendChild(actions);

        tableBody.appendChild(row);

    }


    // Display a message if no users match

    if (filteredUsers.length === 0) {

        const row = document.createElement("tr");

        const cell = document.createElement("td");

        cell.colSpan = 8;

        cell.textContent = "No matching users found.";

        row.appendChild(cell);

        tableBody.appendChild(row);

    }

    document.getElementById("userCount").textContent =
        filteredUsers.length + " of " + allUsers.length + " users";

    updatePagination();

}


// Update pagination controls

function updatePagination() {

    const totalPages = Math.max(
        1,
        Math.ceil(filteredUsers.length / usersPerPage)
    );

    document.getElementById("pageNumber").textContent =
        "Page " + currentPage + " of " + totalPages;

    document.getElementById("previousPage").disabled =
        currentPage === 1;

    document.getElementById("nextPage").disabled =
        currentPage >= totalPages;

    document.getElementById("pagination").hidden =
        totalPages <= 1;

}


// Previous page

document.getElementById("previousPage")
    .addEventListener("click", function() {

        if (currentPage > 1) {

            currentPage--;

            displayUsers();

        }

    });


// Next page

document.getElementById("nextPage")
    .addEventListener("click", function() {

        const totalPages = Math.ceil(
            filteredUsers.length / usersPerPage
        );

        if (currentPage < totalPages) {

            currentPage++;

            displayUsers();

        }

    });


// Apply filters when values change

search.addEventListener("input", filterUsers);

roleFilter.addEventListener("change", filterUsers);

statusFilter.addEventListener("change", filterUsers);

departmentFilter.addEventListener("change", filterUsers);


// Reset all filters

document.getElementById("resetFilters")
    .addEventListener("click", function() {

        search.value = "";

        roleFilter.value = "";

        statusFilter.value = "";

        departmentFilter.value = "";

        filterUsers();

    });


// Load users when the page opens

loadUsers();