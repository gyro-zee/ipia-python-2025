const API_URL = "http://127.0.0.1:8000/api/";
const TOKEN_URL = "http://127.0.0.1:8000/api/token/";

let accessToken = "";

// --- LOGIN ---
document.getElementById("login-btn").addEventListener("click", async () => {
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    const response = await fetch(TOKEN_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ username, password }),
});

    const data = await response.json();

    if (response.ok) {
        accessToken = data.access;
        document.getElementById("login-msg").textContent = "✅ Inicio de sesión correcto";
        document.getElementById("login-section").classList.add("hidden");
        document.getElementById("books-section").classList.remove("hidden");
    } else {
        document.getElementById("login-msg").textContent = "❌ Usuario o contraseña incorrectos";
}});

// --- CARGAR LIBROS ---
document.getElementById("load-books").addEventListener("click", async () => {

    const response = await fetch(API_URL + "libros/");
    const data = await response.json();

    const list = document.getElementById("book-list");
    list.innerHTML = "";

    data.results.forEach((book) => {
        const li = document.createElement("li");
        li.innerHTML = `
            <strong>${book.titulo}</strong><br>
            Autor: ${book.autor} | Género: ${book.genero}<br>
            Publicado: ${book.publicado} | Precio: ${book.precio} €
        `;
        list.appendChild(li);
    });
});

// --- AGREGAR LIBRO ---
document.getElementById("add-book").addEventListener("click", async () => {
    const libro = {
        titulo: document.getElementById("titulo").value,
        autor: document.getElementById("autor").value,
        genero: document.getElementById("genero").value,
        publicado: document.getElementById("publicado").value,
        precio: document.getElementById("precio").value,
    };

    const response = await fetch(API_URL + "libros/", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "Authorization": `Bearer ${accessToken}`,
        },
        body: JSON.stringify(libro),
    });

    if (response.ok) {
        document.getElementById("add-msg").textContent = "✅ Libro agregado correctamente";
    } else {
        document.getElementById("add-msg").textContent = "❌ No autorizado o error al agregar libro";
    }
});