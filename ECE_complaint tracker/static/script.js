
async function loadComplaints() {
    const table = document.getElementById("complaintTable");

    try {
        const response = await fetch("/api/complaints");

        if (!response.ok) {
            throw new Error("Failed to load complaints");
        }

        const complaints = await response.json();

        table.innerHTML = "";

        let unresolved = 0;
        let resolved = 0;

        complaints.forEach(complaint => {

            if (complaint.resolution_status === "Unresolved") {
                unresolved++;
            } else {
                resolved++;
            }

            const createdDate = new Date(complaint.created_at);

            const currentDate = new Date();

            const hoursOld =
                (currentDate - createdDate) / (1000 * 60 * 60);

            const isOverdue =
                complaint.resolution_status === "Unresolved"
                && hoursOld > 72;

            const row = document.createElement("tr");

            if (isOverdue) {
                row.classList.add("overdue-row");
            }

            const values = [
                complaint.id,
                complaint.consumer_name,
                complaint.complaint_type,
                complaint.resolution_status,
                createdDate.toLocaleString()
            ];

            values.forEach(value => {
                const cell = document.createElement("td");
                cell.textContent = value;
                row.appendChild(cell);
            });

            const actionCell = document.createElement("td");

            const button = document.createElement("button");

            button.textContent =
                complaint.resolution_status === "Resolved"
                ? "Reopen"
                : "Resolve";

            button.addEventListener("click", () => {
                updateStatus(
                    complaint.id,
                    complaint.resolution_status === "Resolved"
                    ? "Unresolved"
                    : "Resolved"
                );
            });

            actionCell.appendChild(button);
            row.appendChild(actionCell);

            table.appendChild(row);
        });

        document.getElementById("totalComplaints").textContent =
            complaints.length;

        document.getElementById("unresolvedComplaints").textContent =
            unresolved;

        document.getElementById("resolvedComplaints").textContent =
            resolved;

    } catch (error) {
        table.innerHTML =
            "<tr><td colspan='6'>Unable to load complaints.</td></tr>";

        console.error(error);
    }
}


// Update complaint status
async function updateStatus(id, status) {

    try {
        const response = await fetch("/api/update-status", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                id: id,
                status: status
            })
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.error || "Update failed");
            return;
        }

        alert("Complaint status updated!");

        loadComplaints();

    } catch (error) {
        alert("Something went wrong!");
        console.error(error);
    }
}


// Load complaints when page opens
loadComplaints();


// Refresh dashboard every minute
setInterval(loadComplaints, 60000);
