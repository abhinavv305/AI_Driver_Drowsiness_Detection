let earData = []
let labels = []

const ctx = document.getElementById("earChart").getContext("2d")

const chart = new Chart(ctx, {
    type: "line",
    data: {
        labels: labels,
        datasets: [
            {
                label: "EAR",
                data: earData,
                borderColor: "#00ffc8",
                borderWidth: 2,
                pointRadius: 0,
                fill: false,
                tension: 0.25
            },
            {
                label: "Threshold",
                data: [],
                borderColor: "red",
                borderWidth: 2,
                borderDash: [6, 6],
                pointRadius: 0,
                fill: false
            }
        ]
    },
    options: {
        animation: false,
        responsive: true,
        scales: {
            x: { ticks: { display: false } },
            y: { min: 0, max: 0.4 }
        }
    }
})

async function updateMetrics() {

    try {

        let res = await fetch("/metrics")
        let data = await res.json()

        document.getElementById("ear").innerText = data.ear.toFixed(2)
        document.getElementById("blink").innerText = data.blink_rate.toFixed(1)
        document.getElementById("blinkCount").innerText = data.blinks
        document.getElementById("yawnCount").innerText = data.yawns

        document.getElementById("scoreText").innerText = Math.floor(data.score) + "%"
        document.getElementById("bar").style.width = data.score + "%"

        let stateDiv = document.getElementById("state")
        stateDiv.innerText = data.state

        stateDiv.className = "state "

        if (data.state === "Awake") stateDiv.classList.add("normal")
        else if (data.state === "Fatigued") stateDiv.classList.add("fatigued")
        else stateDiv.classList.add("critical")

        // ⭐ SIMPLE STABLE GRAPH

        if (earData.length > 25) {
            earData.shift()
            labels.shift()
        }

        earData.push(data.ear)
        labels.push("")

        chart.data.datasets[1].data = Array(earData.length).fill(0.23)

        chart.update('none')
        // ALERT HISTORY

        let box = document.getElementById("alertBox")

        if (box) {

            box.innerHTML = ""

            data.alerts.slice().reverse().forEach(a => {

                let div = document.createElement("div")
                div.innerText = a.time + " → " + a.state
                div.style.marginTop = "6px"

                box.appendChild(div)

            })

        }
    } catch (e) {
        console.log("metrics error")
    }

}

setInterval(updateMetrics, 250)