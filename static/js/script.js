document.addEventListener("DOMContentLoaded", () => {
    const input = document.getElementById("movie_title");
    if (input) {
        input.addEventListener("focus", () => {
            input.parentElement?.classList.add("input-focused");
        });
        input.addEventListener("blur", () => {
            input.parentElement?.classList.remove("input-focused");
        });
    }
});
