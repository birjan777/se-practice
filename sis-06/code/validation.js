function validate(quantity, status) {
  if (!["1", "2", "3", "4"].includes(quantity)) return "Enter 1 to 4";
  if (!["open", "closed"].includes(status)) return "Check desk status";
  return "";
}
