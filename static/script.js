// logic for Form1
document.getElementById("askForm").onsubmit = async (e) => {
    e.preventDefault();
    let formData = new FormData(e.target);

    let loading = document.getElementById("ask loading");
    loading.style.display = "block";   // show loader

    let res = await fetch("/ask", {
        method: "POST",
        body: formData
    });

    let data = await res.json();
    document.getElementById("answer").innerText = data.response;

    loading.style.display = "none";   // hide loader
};
// Refresh button for Ask
document.getElementById("refreshBtn").addEventListener("click", function () {
    document.getElementById("askForm").reset();
    document.getElementById("answer").innerText = "";
    document.getElementById("ask loading").style.display = "none";
});



// logic for Form2
document.getElementById("summaryForm").onsubmit = async (e) => {
    e.preventDefault();
    let formData2 = new FormData(e.target);

    let loading2 = document.getElementById("summary loading");
    loading2.style.display = "block";   // show loader

    let res = await fetch("/summarize", {
        method: "POST",
        body: formData2
    });

    let data = await res.json();
    document.getElementById("summary").innerText = data.response;

    loading2.style.display = "none";   // hide loader
};
// Refresh button for Summarize
document.getElementById("summaryRefreshBtn").addEventListener("click", function () {
    document.getElementById("summaryForm").reset();
    document.getElementById("summary").innerText = "";
    document.getElementById("summary loading").style.display = "none";
});