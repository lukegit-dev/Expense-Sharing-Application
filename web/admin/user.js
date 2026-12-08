// Get the selected user ID

const params = new URLSearchParams(window.location.search);
const userID = params.get("user_id");


// Retrieve the selected user

async function loadUser() {

    if (!userID) {
        document.getElementById("message").textContent =
            "No user has been selected.";

        document.getElementById("userName").textContent =
            "User Details";

        return;
    }

    try {

        const response = await fetch(
            "/backend/users/get?user_id="
            + encodeURIComponent(userID)
        );

        const data = await response.json();

        if (!response.ok) {

            document.getElementById("message").textContent =
                data.message || "Unable to retrieve user.";

            document.getElementById("userName").textContent =
                "User Details";

            return;
        }

        displayUser(data.user);

    } catch (error) {

        document.getElementById("message").textContent =
            "Unable to connect to the backend.";

        document.getElementById("userName").textContent =
            "User Details";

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
        user.Department_ID ?? "Not assigned";

    document.getElementById("jobTitle").textContent =
        user.Title || "Not provided";

    document.getElementById("accountType").textContent =
        user.Type;

    document.getElementById("accountStatus").textContent =
        user.User_Status;

    document.getElementById("editLink").href =
        "user-edit.html?user_id=" + encodeURIComponent(user.ID);

    document.getElementById("userDetails").hidden = false;

    document.title = user.Name + " - User Details";

}


// Load user information when the page opens

loadUser();