
const tableBody = document.getElementById("budgetTableBody");
const message = document.getElementById("message");
const search = document.getElementById("search");
const yearFilter = document.getElementById("yearFilter");
const departmentFilter = document.getElementById("departmentFilter");
const statusFilter = document.getElementById("statusFilter");

let budgets = [];
let departments = [];

async function loadBudgets() {

    try {
        const contextResponse = await fetch("/backend/budgets/context");
        const response = await fetch("/backend/budgets/list");

        if (contextResponse.status === 401 || response.status === 401) {
            window.location.href = "/web/init/login.html";
            return;
        }

        if (!contextResponse.ok || !response.ok) {
            message.textContent = "Unable to retrieve budgets.";
            return;
        }

        const context = await contextResponse.json();
        const data = await response.json();

        departments = context.departments;
        budgets = data.budgets;

        budgets.sort((a, b) => b.ID - a.ID);

        if (context.role === "admin") {
            document.getElementById("createBudget").hidden = false;
        }

        for (const department of departments) {
            departmentFilter.add(new Option(department.Name, department.ID));
        }

        const years = [...new Set(budgets.map(budget => budget.Year))];

        for (const year of years.sort((a, b) => b - a)) {
            yearFilter.add(new Option(year + "/" + (Number(year) + 1), year));
        }

        displayBudgets();

    } catch (error) {
        message.textContent = "Unable to retrieve budgets.";
        console.error(error);
    }
}


function displayBudgets() {

    tableBody.innerHTML = "";

    const term = search.value.toLowerCase().trim();

    const results = budgets.filter(budget => {

        const matchesSearch = (
            String(budget.ID).includes(term) ||
            budget.Name.toLowerCase().includes(term) ||
            (budget.Description || "").toLowerCase().includes(term)
        );

        const matchesYear = !yearFilter.value ||
            String(budget.Year) === yearFilter.value;

        const matchesStatus = !statusFilter.value ||
            budget.Status === statusFilter.value;

        let department = budget.Department_ID;

        if (department === null) {
            department = "organisation";
        }

        const matchesDepartment = !departmentFilter.value ||
            String(department) === departmentFilter.value;

        return matchesSearch && matchesYear &&
            matchesStatus && matchesDepartment;
    });

    for (const budget of results) {

        const row = tableBody.insertRow();

        const department = departments.find(
            department => department.ID === budget.Department_ID
        );

        let name = "All Departments";

        if (budget.Department_ID !== null) {
            name = department ? department.Name : "Unknown Department";
        }

        row.insertCell().textContent = budget.ID;
        row.insertCell().textContent = budget.Name;
        row.insertCell().textContent = name;
        row.insertCell().textContent = budget.Year + "/" + (Number(budget.Year) + 1);
        row.insertCell().textContent = "£" + Number(budget.Amount).toLocaleString(
            "en-GB", { minimumFractionDigits: 2, maximumFractionDigits: 2 }
        );

        row.insertCell().textContent = "£" + Number(budget.Spent_Amount).toLocaleString(
            "en-GB", { minimumFractionDigits: 2, maximumFractionDigits: 2 }
        );

        row.insertCell().textContent = "£" + Number(budget.Remaining_Amount).toLocaleString(
            "en-GB", { minimumFractionDigits: 2, maximumFractionDigits: 2 }
        );

        const status = document.createElement("span");

        status.textContent = budget.Status;
        status.className = budget.Status === "open"
            ? "status-enabled" : "status-disabled";

        row.insertCell().appendChild(status);
    }

    document.getElementById("budgetCount").textContent =
        results.length + " of " + budgets.length + " budgets";

    message.textContent = results.length ? "" : "No matching budgets found.";
}


search.addEventListener("input", displayBudgets);
yearFilter.addEventListener("change", displayBudgets);
departmentFilter.addEventListener("change", displayBudgets);
statusFilter.addEventListener("change", displayBudgets);

document.getElementById("resetFilters").addEventListener("click", function() {

    search.value = "";
    yearFilter.value = "";
    departmentFilter.value = "";
    statusFilter.value = "";

    displayBudgets();
});

loadBudgets();