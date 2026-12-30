
document.addEventListener("DOMContentLoaded", function () {
    const form = document.querySelector("form");

    if (!form) return;

    form.addEventListener("submit", function (event) {
        const tavg = Number(form.elements["tavg"].value);
        const tmin = Number(form.elements["tmin"].value);
        const tmax = Number(form.elements["tmax"].value);
        const prcp = Number(form.elements["prcp"].value);

        if (tmin > tmax) {
            event.preventDefault();
            alert("Minimum temperature cannot be greater than maximum temperature.");
            return;
        }

        if (tavg < tmin || tavg > tmax) {
            event.preventDefault();
            alert("Average temperature should be between minimum and maximum temperature.");
            return;
        }

        if (prcp < 0) {
            event.preventDefault();
            alert("Precipitation cannot be negative.");
        }
    });
});
