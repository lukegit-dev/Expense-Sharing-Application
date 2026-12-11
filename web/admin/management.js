// Shared user management permissions and department information.
let managementContext;

async function loadManagementContext() {
    const response = await fetch("/backend/users/context", { cache: "no-store" });
    if (response.status === 401) {
        window.location.href = "/web/init/login.html";
        throw new Error("Session expired");
    }
    const data = await response.json();
    if (!response.ok) {
        throw new Error(data.message || "Unable to load management permissions.");
    }
    managementContext = data;
    if (data.actor.Type === "team_leader") {
        for (const link of document.querySelectorAll('a[href="../admin.html"]')) {
            link.href = "/web/team-leader.html";
            link.textContent = "Team Leader";
        }
    }
    return data;
}

function isAdmin() {
    return managementContext.actor.Type === "admin";
}

function canEditUser(user) {
    return isAdmin() || (user.Type === "standard" &&
        String(user.Department_ID) === String(managementContext.actor.Department_ID));
}

function departmentName(id) {
    if (id === null || id === undefined || id === "") return "Not assigned"; // https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Expressions_and_operators
    const department = managementContext.departments.find(d => String(d.ID) === String(id)); // https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/find
    return department ? department.Name : "Department " + id; // https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Conditional_operator
}

function fillDepartments(select, allowUnassigned) {
    select.replaceChildren();
    if (allowUnassigned) select.add(new Option("Not assigned", ""));
    for (const department of managementContext.departments) {
        select.add(new Option(department.Name, department.ID));
    }
}

function configureAccountForm() {
    const department = document.getElementById("department");
    const role = document.getElementById("role");
    fillDepartments(department, isAdmin());
    if (!isAdmin()) {
        department.value = managementContext.actor.Department_ID;
        department.disabled = true;
        role.value = "standard";
        role.disabled = true;
    }
}
