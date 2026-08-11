document.querySelectorAll(".contact").forEach(button => {
    button.addEventListener("click", () => {
        const box = document.getElementById(button.dataset.target);
        box.classList.toggle("show");
        button.textContent = box.classList.contains("show")
            ? "Hide contact details"
            : "Show contact details";
    });
});
