window.addEventListener("scroll", () => {

    const winScroll = document.documentElement.scrollTop;

    const height =
        document.documentElement.scrollHeight -
        document.documentElement.clientHeight;

    const scrolled = (winScroll / height) * 100;

    const progress = document.getElementById("progress-bar");

    if (progress) {
        progress.style.width = scrolled + "%";
    }

});

const form = document.querySelector("form");

if (form) {

    form.addEventListener("submit", () => {

        const btn = document.getElementById("submitBtn");

        if (btn) {

            btn.disabled = true;

            btn.innerHTML = `
                <span class="spinner-border spinner-border-sm me-2"></span>
                Submitting...
            `;

        }

    });

}