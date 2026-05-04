async function convert(){

    let amount = document.getElementById("amount").value;
    let from = document.getElementById("from").value;
    let to = document.getElementById("to").value;

    // MOCK rates (replace with API later)
    const rates = {
        USD:1,
        INR:83,
        EUR:0.92,
        GBP:0.78,
        JPY:150,
        CNY:7.2
    };

    let usd = amount / rates[from];
    let result = usd * rates[to];

    document.getElementById("result").innerText =
        result.toFixed(2) + " " + to;
}