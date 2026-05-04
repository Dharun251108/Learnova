function calc(value){
    document.getElementById("screen").value += value;
}

function result(){
    try{
        document.getElementById("screen").value =
        eval(document.getElementById("screen").value);
    } catch {
        alert("Error");
    }
}

function clearScreen(){
    document.getElementById("screen").value = "";
}