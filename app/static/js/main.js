// Main JavaScript file
// Right now it just hides flash messages after a few seconds.
// More will be added in later phases (inbox, quiz, etc.)

document.addEventListener("DOMContentLoaded", function () {
    var flashMessages = document.querySelectorAll(".flash");

    flashMessages.forEach(function (message) {
        setTimeout(function () {
            message.style.display = "none";
        }, 5000); // 5 seconds
    });
});
