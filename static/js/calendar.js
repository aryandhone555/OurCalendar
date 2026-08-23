const viewSelector = document.getElementById("view-selector");
const previousButton = document.getElementById("previous-button");
const nextButton = document.getElementById("next-button");
const currentPeriod = document.getElementById("current-period");
const calendarView = document.getElementById("calendar-view");

const uploadButton =
    document.getElementById("upload-button");

const photoInput =
    document.getElementById("photo-input");


let currentDate = new Date();
let currentView = "date";


/* ---------------------------------------
   HELPERS
--------------------------------------- */

function formatDate(date) {

    return date.toLocaleDateString("en-GB", {
        day: "numeric",
        month: "short",
        year: "numeric"
    });

}


function formatMonth(date) {

    return date.toLocaleDateString("en-US", {
        month: "long",
        year: "numeric"
    });

}


function formatYear(date) {

    return date.getFullYear().toString();

}


/* ---------------------------------------
   HEADER
--------------------------------------- */

function updateHeader() {

    if (currentView === "date") {

        currentPeriod.textContent = formatDate(currentDate);

    }

    else if (currentView === "month") {

        currentPeriod.textContent = formatMonth(currentDate);

    }

    else if (currentView === "year") {

        currentPeriod.textContent = formatYear(currentDate);

    }

}


/* ---------------------------------------
   DATE VIEW
--------------------------------------- */

function renderDateView() {

    const weekday = currentDate.toLocaleDateString("en-US", {
        weekday: "long"
    });


    const fullDate = currentDate.toLocaleDateString("en-US", {
        day: "numeric",
        month: "long",
        year: "numeric"
    });


    calendarView.innerHTML = `

        <div class="date-view">

            <div class="date-heading">
                ${weekday} · ${fullDate}
            </div>


            <div class="photos">

                <div class="polaroid aryan-card">

                    <div class="photo-placeholder">
                        Aryan
                    </div>

                    <div class="polaroid-name">
                        aryan
                    </div>

                </div>


                <div class="polaroid aditi-card">

                    <div class="photo-placeholder">
                        Aditi
                    </div>

                    <div class="polaroid-name">
                        aditi
                    </div>

                </div>

            </div>

        </div>

    `;

}


/* ---------------------------------------
   MONTH VIEW
--------------------------------------- */

function renderMonthView() {

    const year = currentDate.getFullYear();
    const month = currentDate.getMonth();

    const firstDay = new Date(year, month, 1).getDay();
    const daysInMonth = new Date(year, month + 1, 0).getDate();


    let html = `

        <div class="month-view">

            <div class="weekdays">

                <span>sun</span>
                <span>mon</span>
                <span>tue</span>
                <span>wed</span>
                <span>thu</span>
                <span>fri</span>
                <span>sat</span>

            </div>

            <div class="month-grid">
    `;


    for (let i = 0; i < firstDay; i++) {

        html += `
            <div class="day empty"></div>
        `;

    }


    for (let day = 1; day <= daysInMonth; day++) {

        html += `

            <button
                class="day"
                data-day="${day}"
                type="button"
            >

                <span class="day-number">
                    ${day}
                </span>

                <div class="thumbnail-dots">

                    <span class="thumbnail-placeholder aryan-dot"></span>

                    <span class="thumbnail-placeholder aditi-dot"></span>

                </div>

            </button>

        `;

    }


    html += `

            </div>

        </div>

    `;


    calendarView.innerHTML = html;


    document.querySelectorAll(".day:not(.empty)").forEach(dayButton => {

        dayButton.addEventListener("click", () => {

            const selectedDay = Number(dayButton.dataset.day);

            currentDate = new Date(
                year,
                month,
                selectedDay
            );

            currentView = "date";

            viewSelector.value = "date";

            render();

        });

    });

}


/* ---------------------------------------
   YEAR VIEW
--------------------------------------- */

function renderYearView() {

    const year = currentDate.getFullYear();


    const months = [
        "January",
        "February",
        "March",
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December"
    ];


    let html = `

        <div class="year-view">

    `;


    months.forEach((month, index) => {

        html += `

            <button
                class="year-month"
                data-month="${index}"
                type="button"
            >

                <span class="mini-month-name">
                    ${month}
                </span>

                <span class="mini-month-year">
                    ${year}
                </span>

            </button>

        `;

    });


    html += `

        </div>

    `;


    calendarView.innerHTML = html;


    document.querySelectorAll(".year-month").forEach(monthButton => {

        monthButton.addEventListener("click", () => {

            const selectedMonth =
                Number(monthButton.dataset.month);


            currentDate = new Date(
                year,
                selectedMonth,
                1
            );


            currentView = "month";

            viewSelector.value = "month";

            render();

        });

    });

}


/* ---------------------------------------
   RENDER
--------------------------------------- */

function render() {

    updateHeader();


    if (currentView === "date") {

        renderDateView();

    }

    else if (currentView === "month") {

        renderMonthView();

    }

    else {

        renderYearView();

    }

}


/* ---------------------------------------
   VIEW SWITCHING
--------------------------------------- */

viewSelector.addEventListener("change", () => {

    currentView = viewSelector.value;

    render();

});


/* ---------------------------------------
   PREVIOUS
--------------------------------------- */

previousButton.addEventListener("click", () => {

    if (currentView === "date") {

        currentDate.setDate(
            currentDate.getDate() - 1
        );

    }

    else if (currentView === "month") {

        currentDate.setMonth(
            currentDate.getMonth() - 1
        );

    }

    else {

        currentDate.setFullYear(
            currentDate.getFullYear() - 1
        );

    }


    render();

});


/* ---------------------------------------
   NEXT
--------------------------------------- */

nextButton.addEventListener("click", () => {

    if (currentView === "date") {

        currentDate.setDate(
            currentDate.getDate() + 1
        );

    }

    else if (currentView === "month") {

        currentDate.setMonth(
            currentDate.getMonth() + 1
        );

    }

    else {

        currentDate.setFullYear(
            currentDate.getFullYear() + 1
        );

    }


    render();

});


/* ---------------------------------------
   INITIAL RENDER
--------------------------------------- */

render();

/* ---------------------------------------
   PHOTO UPLOAD
--------------------------------------- */

uploadButton.addEventListener("click", () => {

    photoInput.click();

});


photoInput.addEventListener("change", async () => {

    const file = photoInput.files[0];

    if (!file) {
        return;
    }


    const uploadDate =
        currentDate.toISOString().split("T")[0];


    const formData = new FormData();

    formData.append("image", file);
    formData.append("date", uploadDate);


    const csrfToken =
        document.querySelector(
            "[name=csrfmiddlewaretoken]"
        ).value;


    try {

        uploadButton.disabled = true;

        uploadButton.textContent = "uploading...";


        const response = await fetch(
            "/upload/",
            {
                method: "POST",

                headers: {
                    "X-CSRFToken": csrfToken,
                },

                body: formData,
            }
        );


        const data = await response.json();


        if (!response.ok) {
            throw new Error(
                data.error || "Upload failed."
            );
        }


        uploadButton.textContent = "uploaded ✓";


        setTimeout(() => {

            uploadButton.textContent = "+ upload";

        }, 1500);


        photoInput.value = "";

        render();


    } catch (error) {

        console.error(error);

        alert(error.message);

        uploadButton.textContent = "+ upload";


    } finally {

        uploadButton.disabled = false;

    }

});