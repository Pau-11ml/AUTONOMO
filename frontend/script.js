const form = document.getElementById("form");
const resultado = document.getElementById("resultado");
const loading = document.getElementById("loading");
const error = document.getElementById("error");

form.addEventListener("submit", async (e) => {
  e.preventDefault();

  resultado.innerText = "";
  error.innerText = "";

  const data = Object.fromEntries(new FormData(e.target));

  try {
    const response = await fetch("http://127.0.0.1:8000/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data)
    });

    if (!response.ok) {
      throw new Error("Error en el servidor");
    }

    const result = await response.json();

    resultado.innerText =
      result.prediction === 1
        ? "✅ Agua potable"
        : "❌ Agua NO potable";

  } catch (err) {
    error.innerText = "❌ Error al conectar con el backend";
    console.error(err);
  }
});
