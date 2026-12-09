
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


loadExpenses();
