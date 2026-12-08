// Get the selected user ID from the URL

const params = new URLSearchParams(window.location.search);
const userID = params.get("user_id");

const form = document.getElementById("editUser");
const message = document.getElementById("message");


// Retrieve the selected user's information

async function loadUser() {

    if (!userID) {

        message.textContent = "No user has been selected.";
        return;

    }

    try {

        const response = await fetch(
            "/backend/users/get?user_id="
            + encodeURIComponent(userID)
        );

        const data = await response.json();

        if (!response.ok) {

            message.textContent = data.message
                || "Unable to retrieve user.";

            return;

        }

        populateForm(data.user);

    } catch (error) {

        message.textContent = "Error connecting to the backend.";

        console.error(error);

    }

}


// Populate the form with existing user information

function populateForm(user) {

    document.getElementById("userId").value = user.ID;

    document.getElementById("name").value = user.Name;

    document.getElementById("username").value = user.Username;

    document.getElementById("email").value = user.Email;

    document.getElementById("address").value = user.Address || "";

    document.getElementById("department").value =
        user.Department_ID ?? "";

    document.getElementById("title").value = user.Title || "";

    document.getElementById("role").value = user.Type;

    document.getElementById("status").value = user.User_Status;

    document.getElementById("pageTitle").textContent =
        "Edit User - " + user.Name;

    document.getElementById("cancelLink").href =
        "user.html?user_id=" + encodeURIComponent(user.ID);

    document.title = "Edit User - " + user.Name;

    form.hidden = false;

    message.textContent = "";

}


// Load the user when the page opens

loadUser();