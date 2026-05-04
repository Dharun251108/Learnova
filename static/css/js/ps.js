function buildPS(){
    let total = 0;

    document.querySelectorAll(".ps select").forEach(sel => {
        total += parseInt(sel.value.split("-")[1]);
    });

    document.getElementById("total").innerText =
        "🎮 PS Total: $" + total;
}