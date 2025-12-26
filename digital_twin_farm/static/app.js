function animate(el, start, end, duration = 800) {
    let startTime = null;

    function step(time) {
        if (!startTime) startTime = time;
        const progress = Math.min((time - startTime) / duration, 1);
        el.innerText = Math.floor(progress * (end - start) + start);
        if (progress < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
}

function runSimulation() {
    fetch("/simulate")
        .then(res => res.json())
        .then(data => {
            animate(day, Number(day.innerText), data.day);
            weather.innerText = data.weather;
            animate(animals, Number(animals.innerText), data.animals);
            animate(balance, Number(balance.innerText), data.balance, 1200);
        });
}

function addAnimal() {
    fetch("/add-animal")
        .then(() => {
            animate(animals, Number(animals.innerText), Number(animals.innerText) + 1);
        });
}
function feedAll() {
    fetch("/feed-all")
        .then(() => {
            animals.innerText = animals.innerText; // უბრალოდ animation არ სჭირდება
            alert("All animals have been fed!");
        });
}
function triggerEvent() {
    fetch("/random-event")
        .then(res => res.json())
        .then(data => {
            document.getElementById("event-message").innerText = data.message;
        });
}
function showHealth() {
    fetch("/health-stats")
        .then(res => res.json())
        .then(data => {
            document.getElementById("health-message").innerText = "Average Health: " + data.average_health;
        });
}
const day = document.getElementById("day");
const weather = document.getElementById("weather");
const animals = document.getElementById("animals");
const balance = document.getElementById("balance");
const eventMessage = document.getElementById("event-message");

function animate(el, start, end, duration = 800) {
    let startTime = null;
    function step(time) {
        if (!startTime) startTime = time;
        const progress = Math.min((time - startTime) / duration, 1);
        el.innerText = Math.floor(progress * (end - start) + start);
        if (progress < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
}

function runSimulation() {
    fetch("/simulate")
        .then(res => res.json())
        .then(data => {
            animate(day, Number(day.innerText), data.day);
            weather.innerText = data.weather;
            animate(animals, Number(animals.innerText), data.animals);
            animate(balance, Number(balance.innerText), data.balance, 1200);
        });
}

function addAnimal() {
    fetch("/add-animal")
        .then(() => {
            animate(animals, Number(animals.innerText), Number(animals.innerText) + 1);
        });
}

function feedAll() {
    fetch("/feed-all")
        .then(() => {
            showPopup("All animals have been fed! 🍽");
        });
}

function triggerEvent() {
    fetch("/random-event")
        .then(res => res.json())
        .then(data => {
            showPopup(data.message);
            runSimulation(); // Run day after event
        });
}

function showPopup(msg) {
    eventMessage.innerText = msg;
    eventMessage.classList.add("show");
    setTimeout(() => {
        eventMessage.classList.remove("show");
    }, 1500);
}
