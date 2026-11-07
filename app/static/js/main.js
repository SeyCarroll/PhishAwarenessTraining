document.addEventListener("DOMContentLoaded", function () {
    var flashMessages = document.querySelectorAll(".flash");

    flashMessages.forEach(function (message) {
        setTimeout(function () {
            message.style.display = "none";
        }, 5000);
    });
});
