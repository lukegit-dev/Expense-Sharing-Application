
let allExpenses = [];
let filteredExpenses = [];
let currentPage = 1;
const expensesPerPage = 10;

const tableBody = document.getElementById("expenseTableBody");
const message = document.getElementById("message");
const search = document.getElementById("search");
const resetFilters = document.getElementById("resetFilters");
const previousPage = document.getElementById("previousPage");
const nextPage = document.getElementById("nextPage");
const pageNumber = document.getElementById("pageNumber");


function escapeHTML(value) {
    return String(value ?? "").replace(/[&<>"']/g, character => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#039;"
    })[character]);
}


function showMessage(text, type = "info") {
    if (!message) return;

    message.textContent = text;
    message.className = type;
}


async function loadExpenses() {
    try {
        showMessage("Loading expenses...");

        const response = await fetch("/backend/expenses/list", {
            method: "GET",
            credentials: "same-origin",
            cache: "no-store"
        });

        const data = await response.json();

        if (response.status === 401) {
            window.location.href = "/web/init/login.html";
            return;
        }

        if (!response.ok || data.status !== "success") {
            throw new Error(data.message || "Unable to load expenses");
        }

        allExpenses = Array.isArray(data.expenses) ? data.expenses : [];

        filterExpenses();

        if (allExpenses.length === 0) {
            showMessage("No expenses have been submitted.");
        } else {
            showMessage("");
        }

    } catch (error) {
        console.error("Error loading expenses:", error);
        showMessage(error.message || "An error occurred while loading expenses.", "error");
    }
}


function filterExpenses() {
    const searchTerm = search ? search.value.toLowerCase().trim() : "";

    filteredExpenses = allExpenses.filter(expense => {
        const searchableText = [
            expense.ID,
            expense.user_create_ID,
            expense.Classification,
            expense.Transaction_Type,
            expense.Title,
            expense.Amount,
            expense.Expense_Date,
            expense.Description
        ].join(" ").toLowerCase();

        return searchableText.includes(searchTerm);
    });

    currentPage = 1;
    renderExpenses();
}


function renderExpenses() {
    if (!tableBody) return;

    tableBody.innerHTML = "";

    const startIndex = (currentPage - 1) * expensesPerPage;
    const pageExpenses = filteredExpenses.slice(
        startIndex,
        startIndex + expensesPerPage
    );

    if (pageExpenses.length === 0) {
        tableBody.innerHTML = `
            <tr>
                <td colspan="8">No expenses found.</td>
            </tr>
        `;
    } else {
        pageExpenses.forEach(expense => {
            const row = document.createElement("tr");

            row.innerHTML = `
                <td>${escapeHTML(expense.ID)}</td>
                <td>${escapeHTML(expense.user_create_ID)}</td>
                <td>${escapeHTML(expense.Classification)}</td>
                <td>${escapeHTML(expense.Transaction_Type)}</td>
                <td>${escapeHTML(expense.Title)}</td>
                <td>${escapeHTML(expense.Amount)}</td>
                <td>${escapeHTML(expense.Expense_Date)}</td>
                <td>${escapeHTML(expense.Description)}</td>
            `;

            tableBody.appendChild(row);
        });
    }

    updatePagination();
}


function updatePagination() {
    const totalPages = Math.max(
        1,
        Math.ceil(filteredExpenses.length / expensesPerPage)
    );

    if (pageNumber) {
        pageNumber.textContent = `Page ${currentPage} of ${totalPages}`;
    }

    if (previousPage) {
        previousPage.disabled = currentPage <= 1;
    }

    if (nextPage) {
        nextPage.disabled = currentPage >= totalPages;
    }
}


if (search) {
    search.addEventListener("input", filterExpenses);
}

if (resetFilters) {
    resetFilters.addEventListener("click", () => {
        if (search) search.value = "";

        filterExpenses();
        showMessage("");
    });
}

if (previousPage) {
    previousPage.addEventListener("click", () => {
        if (currentPage > 1) {
            currentPage--;
            renderExpenses();
        }
    });
}

if (nextPage) {
    nextPage.addEventListener("click", () => {
        const totalPages = Math.ceil(
            filteredExpenses.length / expensesPerPage
        );

        if (currentPage < totalPages) {
            currentPage++;
            renderExpenses();
        }
    });
}


loadExpenses();
