const counterDisplay = document.querySelector('.box');



document.addEventListener('DOMContentLoaded', () => {
    //DOMContentLoaded => Qd le html est chargé en entier, on met à jour la valeur avec la val serv
    getValue();
});

setInterval(getValue, 5000);

function getValue() {
    fetch('/get_value')
        .then(response => response.json())
        .then(data => {
            counterDisplay.textContent = data.count;
        });
}

function add() {
    fetch('/add', { method: 'POST' })
        .then(response => response.json())
        .then(data => {
            counterDisplay.textContent = data.count;
        });
}


function sub() {
    fetch('/sub', { method: 'POST' })
        .then(response => response.json())
        .then(data => {
            counterDisplay.textContent = data.count;
        });
}