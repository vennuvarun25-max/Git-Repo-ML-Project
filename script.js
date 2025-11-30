document.getElementById("predictBtn").onclick = async function () {
    let cgpa = document.getElementById("cgpa").value;
    let internships = document.getElementById("internships").value;
    let aptitude = document.getElementById("aptitude").value;
    let communication = document.getElementById("communication").value;

    if (!cgpa || !internships || !aptitude || !communication) {
        alert("Please fill all fields");
        return;
    }

    let res = await fetch("http://127.0.0.1:5000/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            cgpa, internships, aptitude, communication
        })
    });

    let data = await res.json();
    let prob = data.probability;

    document.getElementById("result").classList.remove("hidden");

    document.getElementById("fill").style.width = prob + "%";
    document.getElementById("percent").innerText = prob + "%";

 let suggestion = [];

if (cgpa < 7) suggestion.push("Improve your CGPA");
if (internships < 1) suggestion.push("Try to do at least 1 internship");
if (aptitude < 60) suggestion.push("Increase your aptitude score with practice tests");
if (communication < 6) suggestion.push("Work on communication skills through speaking exercises");

if (prob >= 70) {
    document.getElementById("msg").innerText = "Great! High chance of placement 🎉";
} else if (prob >= 40) {
    document.getElementById("msg").innerText = "Moderate chance. Recommended: " + suggestion.join(", ");
} else {
    document.getElementById("msg").innerText = 
        "Low chance. Improve: " + suggestion.join(", ");
}
};

document.getElementById("resetBtn").onclick = function () {
    document.getElementById("cgpa").value = "";
    document.getElementById("internships").value = "";
    document.getElementById("aptitude").value = "";
    document.getElementById("communication").value = "";

    document.getElementById("result").classList.add("hidden");
    document.getElementById("fill").style.width = "0%";
};