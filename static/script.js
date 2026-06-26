// Load all coffees
async function loadCoffees() {

    const response = await fetch("/get_coffees");
    const coffees = await response.json();

    const coffeeList = document.getElementById("coffeeList");
    coffeeList.innerHTML = "";

    coffees.forEach(coffee => {

        let image = "☕";

        if (coffee.name.toLowerCase().includes("latte"))
            image = "🥛";

        else if (coffee.name.toLowerCase().includes("cold"))
            image = "🧋";

        else if (coffee.name.toLowerCase().includes("mocha"))
            image = "🍫";

        else if (coffee.name.toLowerCase().includes("espresso"))
            image = "☕";

        else if (coffee.name.toLowerCase().includes("americano"))
            image = "🥤";

        coffeeList.innerHTML += `

        <div class="card">

            <div class="left">

                <div class="image">
                    ${image}
                </div>

                <div class="details">

                    <h2>${coffee.name}</h2>

                    <p>${coffee.description}</p>

                    <div class="vote">
                        Votes:
                        <span>${coffee.votes}</span>
                    </div>

                </div>

            </div>

            <button onclick="voteCoffee(${coffee.id})">
                +
            </button>

        </div>

        `;

    });

}

// Vote
async function voteCoffee(id) {

    await fetch(`/vote/${id}`, {
        method: "POST"
    });

    showToast();

    loadCoffees();

}

// Toast Message
function showToast() {

    const toast = document.getElementById("toast");

    toast.classList.add("show");

    setTimeout(() => {
        toast.classList.remove("show");
    }, 1500);

}

window.onload = loadCoffees;