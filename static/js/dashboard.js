// =====================================================
// START DASHBOARD
// =====================================================

document.addEventListener(
    "DOMContentLoaded",
    function () {

        loadYearData();

        loadTopCrimes();

        loadArrestRate();

    }
);


// =====================================================
// CRIME BY YEAR - KPI DATA ONLY (GET /api/crime-by-year)
// =====================================================

async function loadYearData() {

    try {

        const response =
            await fetch("/api/crime-by-year");

        const data =
            await response.json();


        if (!response.ok) {
            throw new Error("Failed to load yearly data");
        }


        const counts =
            data.map(item => item.crime_count);


        // Total crimes

        const total =
            counts.reduce(
                (sum, value) => sum + value,
                0
            );


        document.getElementById(
            "totalCrimes"
        ).textContent =
            total.toLocaleString();


        // Highest crime year

        if (data.length > 0) {

            const highest =
                data.reduce(
                    (max, item) =>
                        item.crime_count >
                        max.crime_count
                            ? item
                            : max
                );


            document.getElementById(
                "highestYear"
            ).textContent =
                highest.year;
        }

    }

    catch (error) {

        console.error(error);

    }
}


// =====================================================
// TOP CRIMES - KPI DATA ONLY (GET /api/top-crimes)
// =====================================================

async function loadTopCrimes() {

    try {

        const response =
            await fetch("/api/top-crimes");

        const data =
            await response.json();


        if (!response.ok) {
            throw new Error("Failed to load top crimes");
        }


        // Most common crime

        if (data.length > 0) {

            document.getElementById(
                "commonCrime"
            ).textContent =
                data[0].primary_type;

        }

    }

    catch (error) {

        console.error(error);

    }
}


// =====================================================
// ARREST RATE - KPI DATA ONLY (GET /api/arrest-rate)
// =====================================================

async function loadArrestRate() {

    try {

        const response =
            await fetch("/api/arrest-rate");

        const data =
            await response.json();


        if (!response.ok) {
            throw new Error("Failed to load arrest rate");
        }


        document.getElementById(
            "arrestRate"
        ).textContent =
            data.arrest_rate + "%";

    }

    catch (error) {

        console.error(error);

    }
}


// =====================================================
// AUTO-POPULATE YEAR FROM DATE
// =====================================================

document.getElementById("addDate").addEventListener("change", function() {
    if (this.value) {
        const year = new Date(this.value).getFullYear();
        document.getElementById("addYear").value = year;
    }
});

document.getElementById("updateDate").addEventListener("change", function() {
    if (this.value) {
        const year = new Date(this.value).getFullYear();
        document.getElementById("updateYear").value = year;
    }
});


// =====================================================
// CRUD - CREATE CRIME (POST /api/crimes)
// =====================================================

document.getElementById(
    "addCrimeForm"
).addEventListener(
    "submit",
    async function (event) {

        event.preventDefault();


        const crimeData = {

            Date:
                document.getElementById(
                    "addDate"
                ).value,

            primary_type:
                document.getElementById(
                    "addPrimaryType"
                ).value,

            description:
                document.getElementById(
                    "addDescription"
                ).value,

            arrest:
                parseInt(
                    document.getElementById(
                        "addArrest"
                    ).value
                ),

            year:
                parseInt(
                    document.getElementById(
                        "addYear"
                    ).value
                )

        };


        try {

            const response =
                await fetch(
                    "/api/crimes",
                    {

                        method: "POST",

                        headers: {
                            "Content-Type":
                                "application/json"
                        },

                        body:
                            JSON.stringify(
                                crimeData
                            )

                    }
                );


            const result =
                await response.json();


            const messageEl =
                document.getElementById(
                    "addMessage"
                );


            if (response.ok) {

                messageEl.textContent =
                    "Crime added successfully! ID: " +
                    result.id;

                messageEl.className =
                    "crud-message success";

                document.getElementById(
                    "addCrimeForm"
                ).reset();

                // Refresh all table and charts
                refreshAllData();

            }

            else {

                messageEl.textContent =
                    result.message ||
                    "Failed to add crime.";

                messageEl.className =
                    "crud-message error";

            }

        }

        catch (error) {

            console.error(error);

            const messageEl =
                document.getElementById(
                    "addMessage"
                );

            messageEl.textContent =
                "Error connecting to server.";

            messageEl.className =
                "crud-message error";

        }

    }
);


// =====================================================
// CRUD - READ SINGLE CRIME (GET /api/crimes/<id>)
// =====================================================

document.getElementById(
    "searchCrimeForm"
).addEventListener(
    "submit",
    async function (event) {

        event.preventDefault();

        const crimeId =
            document.getElementById(
                "searchId"
            ).value;

        const resultDiv =
            document.getElementById(
                "searchResult"
            );


        try {

            const response =
                await fetch(
                    "/api/crimes/" + crimeId
                );

            const data =
                await response.json();


            if (response.ok) {

                resultDiv.textContent =
                    JSON.stringify(
                        data,
                        null,
                        2
                    );

                resultDiv.className =
                    "search-result visible";

            }

            else {

                resultDiv.textContent =
                    "Crime not found (ID: " +
                    crimeId + ")";

                resultDiv.className =
                    "search-result visible";

            }

        }

        catch (error) {

            console.error(error);

            resultDiv.textContent =
                "Error connecting to server.";

            resultDiv.className =
                "search-result visible";

        }

    }
);


// =====================================================
// CRUD - UPDATE CRIME (PUT /api/crimes/<id>)
// =====================================================

document.getElementById(
    "updateCrimeForm"
).addEventListener(
    "submit",
    async function (event) {

        event.preventDefault();

        const crimeId =
            document.getElementById(
                "updateId"
            ).value;


        // Build update data - only include
        // fields that have values

        const updateData = {};

        const dateVal =
            document.getElementById(
                "updateDate"
            ).value;

        if (dateVal) {
            updateData.Date = dateVal;
        }

        const typeVal =
            document.getElementById(
                "updatePrimaryType"
            ).value;

        if (typeVal) {
            updateData.primary_type = typeVal;
        }

        const descVal =
            document.getElementById(
                "updateDescription"
            ).value;

        if (descVal) {
            updateData.description = descVal;
        }

        const arrestVal =
            document.getElementById(
                "updateArrest"
            ).value;

        if (arrestVal !== "") {
            updateData.arrest =
                parseInt(arrestVal);
        }

        const yearVal =
            document.getElementById(
                "updateYear"
            ).value;

        if (yearVal) {
            updateData.year =
                parseInt(yearVal);
        }


        const messageEl =
            document.getElementById(
                "updateMessage"
            );


        if (
            Object.keys(updateData).length === 0
        ) {

            messageEl.textContent =
                "Please fill at least one field to update.";

            messageEl.className =
                "crud-message error";

            return;
        }


        try {

            const response =
                await fetch(
                    "/api/crimes/" + crimeId,
                    {

                        method: "PUT",

                        headers: {
                            "Content-Type":
                                "application/json"
                        },

                        body:
                            JSON.stringify(
                                updateData
                            )

                    }
                );


            const result =
                await response.json();


            if (response.ok) {

                messageEl.textContent =
                    "Crime ID " + crimeId +
                    " updated successfully!";

                messageEl.className =
                    "crud-message success";

                document.getElementById(
                    "updateCrimeForm"
                ).reset();

                // Refresh all table and charts
                refreshAllData();

            }

            else {

                messageEl.textContent =
                    result.message ||
                    "Failed to update crime.";

                messageEl.className =
                    "crud-message error";

            }

        }

        catch (error) {

            console.error(error);

            messageEl.textContent =
                "Error connecting to server.";

            messageEl.className =
                "crud-message error";

        }

    }
);


// =====================================================
// CRUD - DELETE CRIME (DELETE /api/crimes/<id>)
// =====================================================

document.getElementById(
    "deleteCrimeForm"
).addEventListener(
    "submit",
    async function (event) {

        event.preventDefault();

        const crimeId =
            document.getElementById(
                "deleteId"
            ).value;

        const messageEl =
            document.getElementById(
                "deleteMessage"
            );


        // Confirm before deleting

        const confirmed = confirm(
            "Are you sure you want to delete " +
            "Crime ID: " + crimeId + "?"
        );

        if (!confirmed) {
            return;
        }


        try {

            const response =
                await fetch(
                    "/api/crimes/" + crimeId,
                    {

                        method: "DELETE"

                    }
                );


            const result =
                await response.json();


            if (response.ok) {

                messageEl.textContent =
                    "Crime ID " + crimeId +
                    " deleted successfully!";

                messageEl.className =
                    "crud-message success";

                document.getElementById(
                    "deleteCrimeForm"
                ).reset();

                // Refresh all table and charts
                refreshAllData();

            }

            else {

                messageEl.textContent =
                    result.message ||
                    "Failed to delete crime.";

                messageEl.className =
                    "crud-message error";

            }

        }

        catch (error) {

            console.error(error);

            messageEl.textContent =
                "Error connecting to server.";

            messageEl.className =
                "crud-message error";

        }

    }
);


// =====================================================
// HELPER: REFRESH ALL DATA
// =====================================================

function refreshAllData() {
    loadYearData();
    loadTopCrimes();
    loadArrestRate();
}