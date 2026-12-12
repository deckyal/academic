// Apply the saved preference before the page is painted.
(function () {
    "use strict";
    const storageKey = "academic-website-theme";
    const validModes = ["auto", "light", "dark"];
    let mode = "auto";

    try {
        const saved = localStorage.getItem(storageKey);
        if (validModes.includes(saved)) mode = saved;
    } catch (error) {
        // Storage may be disabled; the selector still works on this page.
    }

    function applyTheme(value) {
        if (value === "auto") {
            document.documentElement.removeAttribute("data-theme");
        } else {
            document.documentElement.setAttribute("data-theme", value);
        }
    }

    applyTheme(mode);
    document.addEventListener("DOMContentLoaded", function () {
        const selector = document.getElementById("theme-mode");
        if (!selector) return;
        selector.value = mode;
        selector.hidden = false;
        selector.addEventListener("change", function () {
            mode = selector.value;
            applyTheme(mode);
            try {
                localStorage.setItem(storageKey, mode);
            } catch (error) {
                // Continue without persistence.
            }
        });
    });
})();
