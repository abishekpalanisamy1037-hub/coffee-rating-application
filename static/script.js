
const coffeeList = document.getElementById("coffee-list");

// Load coffee items from Flask
async function loadCoffees() {
    try {
        const response = await fetch("/api/coffees");
        const coffees = await response.json();

        coffeeList.innerHTML = "";

        coffees.forEach(coffee => {
            const card = document.createElement("div");
            card.className = "coffee-card";

            card.innerHTML = `
                <h3>☕ ${coffee.name}</h3>
                <p>${coffee.description}</p>
                <p>Votes: <strong id="votes-${coffee.id}">
                    ${coffee.votes}
                </strong></p>
                <button onclick="voteCoffee(${coffee.id})">
                    Vote ❤️
                </button>
            `;

            coffeeList.appendChild(card);
        });

    } catch (error) {
        coffeeList.innerHTML = "<p>Unable to load coffees.</p>";
        console.error(error);
    }
}

// Send vote to Flask backend
async function voteCoffee(coffeeId) {
    try {
        const response = await fetch(`/api/vote/${coffeeId}`, {
            method: "POST"
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.error || "Voting failed!");
            return;
        }

        document.getElementById(`votes-${coffeeId}`).textContent =
            result.votes;

    } catch (error) {
        alert("Unable to connect to server!");
        console.error(error);
    }
}

// Load coffees when page opens
loadCoffees();
