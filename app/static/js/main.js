document.addEventListener("DOMContentLoaded", function () {
    var flashMessages = document.querySelectorAll(".flash");

    flashMessages.forEach(function (message) {
        setTimeout(function () {
            message.style.display = "none";
        }, 5000);
    });

    var fakeLinks = document.querySelectorAll(".fake-link");
    var warningBox = document.getElementById("link-warning");

    fakeLinks.forEach(function (link) {
        link.addEventListener("click", function (event) {
            event.preventDefault();

            if (warningBox) {
                warningBox.textContent = "In a real email, this link would take you to: " + link.title +
                    ". Always hover over a link to check where it goes before clicking!";
                warningBox.hidden = false;
            }
        });
    });
});
