document.getElementById("note-form").onsubmit = function (event) {
  event.preventDefault();
  alert("Note added!");
  // submit the form after showing the alert so the server receives the data
  this.submit();
};
