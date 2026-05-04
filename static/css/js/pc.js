function buildPC(){
    let total = 0;

    document.querySelectorAll(".pc select").forEach(sel => {
        total += parseInt(sel.value.split("-")[1]);
    });

    document.getElementById("total").innerText =
        "💻 PC Total: $" + total;
}