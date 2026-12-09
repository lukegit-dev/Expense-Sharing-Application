const tableBody = document.getElementById("budgetTableBody");
const message = document.getElementById("message");

let departments = [];


// Retrieve budgets and department information

async function loadBudgets() {

    try {

        const contextResponse = await fetch(
            "/backend/budgets/context"
        );

        if (contextResponse.status === 401) {

            window.location.href = "/web/init/login.html";
            return;

        }

        const context = await contextResponse.json();

        if (!contextResponse.ok) {

            message.textContent = context.message;
            return;

        }

        departments = context.departments;

        if (context.role === "admin") {

            document.getElementById("createBudget").hidden = false;

        }

        const response = await fetch("/backend/budgets/list");

        if (response.status === 401) {

            window.location.href = "/web/init/login.html";
            return;

        }

        const data = await response.json();

        if (!response.ok) {

            message.textContent = data.message;
            return;

        }

        displayBudgets(data.budgets);

    } catch (error) {

        message.textContent = "Unable to retrieve budgets.";

        console.error(error);

    }

}


// Retrieve a department name

function departmentName(departmentID) {

    if (departmentID === null) {

        return "All Departments";

    }

    for (const department of departments) {

        if (department.ID === departmentID) {

            return department.Name;

        }

    }

    return "Unknown Department";

}


// Create a table cell

function createCell(value) {

    const cell = document.createElement("td");

    cell.textContent = value;

    return cell;

}


// Display budgets

function displayBudgets(budgets) {

    tableBody.innerHTML = "";

    if (budgets.length === 0) {

        message.textContent = "No budgets available.";
        return;

    }

    for (const budget of budgets) {

        const row = document.createElement("tr");

        const year = Number(budget.Year);

        const financialYear = year + "/" + (year + 1);

        const amount = Number(budget.Amount).toLocaleString(
            "en-GB",
            {
                style: "currency",
                currency: "GBP"
            }
        );

        row.appendChild(createCell(budget.ID));

        row.appendChild(createCell(budget.Name));

        row.appendChild(
            createCell(departmentName(budget.Department_ID))
        );

        row.appendChild(createCell(financialYear));

        row.appendChild(createCell(amount));

        row.appendChild(createCell(budget.Status));

        tableBody.appendChild(row);

    }

    message.textContent = "";

}


loadBudgets();