const form = document.getElementById("request");
const result = document.getElementById("result");
form.addEventListener("submit", event => {
  event.preventDefault();
  result.textContent = decide(form.elements.quantity.value, form.elements.status.value);
});
form.addEventListener("input", () => {
  result.textContent = "";
});
