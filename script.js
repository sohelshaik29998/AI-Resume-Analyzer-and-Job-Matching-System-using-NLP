function analyzeResume() {
    let resume = document.getElementById("resume").value;

    fetch("/analyze", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ resume: resume })
    })
    .then(response => response.json())
    .then(data => {

        document.getElementById("score").innerText =
            data.score + "/100";

        let mistakes = document.getElementById("mistakes");
        mistakes.innerHTML = "";
        data.mistakes.forEach(item => {
            mistakes.innerHTML += `<li>${item}</li>`;
        });

        let suggestions = document.getElementById("suggestions");
        suggestions.innerHTML = "";
        data.suggestions.forEach(item => {
            suggestions.innerHTML += `<li>${item}</li>`;
        });

        let jobs = document.getElementById("jobs");
        jobs.innerHTML = "";
        data.jobs.forEach(item => {
            jobs.innerHTML += `<li>${item}</li>`;
        });

    });
}