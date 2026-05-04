let board = ["", "", "", "", "", "", "", "", ""];
let current = "X";
let gameActive = true;

function move(index){
    if(board[index] === "" && gameActive){
        board[index] = current;
        document.getElementById(index).innerText = current;

        checkWinner();

        current = current === "X" ? "O" : "X";
    }
}

function checkWinner(){
    const win = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ];

    for(let i of win){
        let [a,b,c] = i;

        if(board[a] && board[a] === board[b] && board[a] === board[c]){
            document.getElementById("status").innerText = board[a] + " Wins!";
            gameActive = false;
        }
    }
}