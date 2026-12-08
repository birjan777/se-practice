const form = document.getElementById("request");
const result = document.getElementById("result");
form.addEventListener("submit", event => {
  event.preventDefault();
  const {quantity, status} = form.elements;
  result.textContent = decide(quantity.value, status.value);
});
form.addEventListener("input", () => {
  result.textContent = "";
});
