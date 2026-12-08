function decide(quantity, status) {
  const error = validate(quantity, status);
  if (error) return error;
  if (status === "closed") return "Desk closed";
  return "Approve " + quantity;
}
