console.log("Main JS Loaded");

// Example: confirmation for form submission
document.addEventListener("DOMContentLoaded", () => {
  const forms = document.querySelectorAll("form");
  forms.forEach(form => {
    form.addEventListener("submit", () => {
      console.log("Form submitted");
    });
  });
});
