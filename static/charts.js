function renderCharts(categories, amounts) {

    new Chart(document.getElementById("pieChart"), {
        type: "pie",
        data: {
            labels: categories,
            datasets: [{
                data: amounts,
                backgroundColor: [
                    "#6366f1",
                    "#22c55e",
                    "#f97316",
                    "#ef4444",
                    "#0ea5e9"
                ]
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true
        }
    });

    new Chart(document.getElementById("barChart"), {
        type: "bar",
        data: {
            labels: categories,
            datasets: [{
                label: "Amount Spent",
                data: amounts,
                backgroundColor: "#6366f1"
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                y: { beginAtZero: true }
            }
        }
    });
}
