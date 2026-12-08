// The demo uses local controls without a submission endpoint.
const controls = document.querySelector("[data-checker]");
const count = document.getElementById("kit-count");
const desk = document.getElementById("desk-status");
const result = document.getElementById("kit-result");
const check = document.getElementById("check-request");

function checkRequest() {
  const valid = /^[1-4]$/.test(count.value);
  count.setAttribute("aria-invalid", String(!valid));
  if (!valid) {
    result.value = result.dataset.invalid;
    count.focus();
    return;
  }
  result.value = desk.value === "open" ? result.dataset.accept : result.dataset.decline;
}

function clearResult() {
  result.value = "";
  count.removeAttribute("aria-invalid");
}

controls.hidden = false;
check.addEventListener("click", checkRequest);
count.addEventListener("input", clearResult);
desk.addEventListener("change", clearResult);
count.addEventListener("keydown", event => {
  if (event.key === "Enter") checkRequest();
});
