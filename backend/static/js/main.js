async function updateMetrics() {

    try {

        let res = await fetch("/metrics")

        let data = await res.json()

        // LIVE METRICS
        document.getElementById("ear").innerText =
            data.ear.toFixed(2)

        document.getElementById("blink").innerText =
            data.blink_rate.toFixed(1)

        document.getElementById("blinkCount").innerText =
            data.blinks

        document.getElementById("yawnCount").innerText =
            data.yawns

        // SCORE
        document.getElementById("scoreText").innerText =
            Math.floor(data.score) + "%"

        document.getElementById("bar").style.width =
            data.score + "%"

        // DRIVER STATE
        let stateDiv =
            document.getElementById("state")

        stateDiv.innerText =
            data.state

        stateDiv.className = "state"

        if (data.state === "Awake") {

            stateDiv.classList.add("normal")

        }

        else if (data.state === "Fatigued") {

            stateDiv.classList.add("fatigued")

        }

        else {

            stateDiv.classList.add("critical")

        }

        // ALERT HISTORY
        let box =
            document.getElementById("alertBox")

        if (box) {
            box.innerHTML = ""

            data.alerts
                .slice()
                .reverse()
                .forEach(a => {

                    let div =
                        document.createElement("div")

                    div.innerText =
                        a.time + " → " + a.state

                    div.style.marginTop = "8px"

                    box.appendChild(div)

                })

        }

        // SESSION TIME
        let timeElement = document.getElementById("sessionTime")

        if (timeElement) {
            let now = new Date()
            timeElement.innerText =
                now.toLocaleTimeString()
        }

        // YAWNING WARNING
        let yawnWarning = document.getElementById("yawnWarning")

        if (yawnWarning) {
            if (
                data.state === "Fatigued"
                && data.yawns > 0
            ) {
                yawnWarning.style.display =
                    "block"
            }

            else {
                yawnWarning.style.display =
                    "none"
            }
        }

        // LATEST SCREENSHOT
        try {

            let shotRes =
                await fetch("/latest_screenshot")

            let shotData =
                await shotRes.json()

            if (shotData.image) {

                document.getElementById(
                    "latestShot"
                ).src =
                    shotData.image +
                    "?t=" +
                    new Date().getTime()
            }
        }

        catch (e) {
            console.log("screenshot error")
        }

    }
    catch (e) {
        console.log("metrics error")
    }

}

setInterval(updateMetrics, 250)