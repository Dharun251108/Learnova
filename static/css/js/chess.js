let selected = null;

function selectCell(id){
    let cell = document.getElementById(id);

    if(selected === null && cell.innerText !== ""){
        selected = id;
    }
    else if(selected !== null){
        document.getElementById(id).innerText =
            document.getElementById(selected).innerText;

        document.getElementById(selected).innerText = "";
        selected = null;
    }
}