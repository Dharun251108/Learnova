let userScore = 0;
let aiScore = 0;

function play(user){

    let choices = ["Rock","Paper","Scissors"];
    let ai = choices[Math.floor(Math.random()*3)];

    let result = "";

    if(user === ai){
        result = "Draw";
    }
    else if(
        (user==="Rock" && ai==="Scissors") ||
        (user==="Paper" && ai==="Rock") ||
        (user==="Scissors" && ai==="Paper")
    ){
        userScore++;
        result = "You Win";
    } else {
        aiScore++;
        result = "AI Wins";
    }

    document.getElementById("result").innerText =
        `You: ${user} | AI: ${ai} → ${result}`;

    document.getElementById("userScore").innerText = userScore;
    document.getElementById("aiScore").innerText = aiScore;
}