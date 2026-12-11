
const approvalMessage = document.getElementById("approvalMessage");
const approvalTableBody = document.getElementById("approvalTableBody");

// Load expenses from the existing backend.
async function loadPendingExpenses() {
    approvalMessage.textContent = "Loading pending expenses...";
    approvalTableBody.replaceChildren();

    try {
        const response = await fetch("/backend/expenses/list", {
            method: "GET",
            credentials: "same-origin"
        });

        const data = await response.json();

        if (!response.ok || data.status !== "success") {
            throw new Error(data.message || "Could not load expenses.");
        }

        const pendingExpenses = data.expenses.filter(
            expense => expense.Status === "Pending"
        );

        if (pendingExpenses.length === 0) {
            approvalMessage.textContent = "There are no pending expenses.";
            return;
        }

        approvalMessage.textContent =
            `${pendingExpenses.length} pending expense(s) found.`;

        pendingExpenses.forEach(expense => {
            const row = document.createElement("tr");

            const values = [
                expense.ID,
                expense.user_create_ID,
                expense.Title,
                expense.Classification,
                `£${Number(expense.Amount).toFixed(2)}`,
                expense.Expense_Date
            ];

            values.forEach(value => {
                const cell = document.createElement("td");
                cell.textContent = value ?? "";
                row.appendChild(cell);
            });

            const decisionCell = document.createElement("td");

            const approveButton = document.createElement("button");
            approveButton.type = "button";
            approveButton.textContent = "Approve";

            approveButton.addEventListener("click", () => {
                processExpense(expense.ID, "approve");
            });

            const rejectButton = document.createElement("button");
            rejectButton.type = "button";
            rejectButton.textContent = "Reject";

            rejectButton.addEventListener("click", () => {
                processExpense(expense.ID, "reject");
            });

            decisionCell.appendChild(approveButton);
            decisionCell.appendChild(rejectButton);

            row.appendChild(decisionCell);
            approvalTableBody.appendChild(row);
        });

    } catch (error) {
        approvalMessage.textContent = error.message;
    }
}


// Approve or reject an expense.
async function processExpense(expenseId, action) {
    let comment = "";

    if (action === "approve") {
        if (!confirm("Are you sure you want to approve this expense?")) {
            return;
        }
    } else {
        comment = prompt("Enter a reason for rejecting this expense:");

        if (comment === null) {
            return;
        }
    }

    try {
        const response = await fetch(
            `/backend/expense_approval/${action}`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                credentials: "same-origin",
                body: JSON.stringify({
                    expense_id: expenseId,
                    comment: comment
                })
            }
        );

        const data = await response.json();

        if (!response.ok || data.status !== "success") {
            throw new Error(data.message || "Could not process expense.");
        }

        alert(data.message);

        await loadPendingExpenses();

    } catch (error) {
        alert(error.message);
    }
}


// Load expenses when the page opens.
loadPendingExpenses();
