# Test 05, b) after a precision reframe pass

## Prompt

Add a dark mode toggle to the settings page. Steps: 1) define color variables for light and dark in one CSS file, 2) add a toggle switch to the settings page with a label, 3) save the choice in local storage, 4) on load, apply the saved choice, falling back to the system setting, 5) check contrast on text and buttons. Do not change other pages' layout. About 200 words.

## Output

1) In styles.css, define --bg, --text, --accent, and --border under :root for light, and the same names under [data-theme="dark"]. Replace hard-coded colors with these variables. 2) In settings.html add a labeled checkbox styled as a switch, id theme-toggle. 3) In theme.js, on change set document.documentElement.dataset.theme and write it to localStorage under theme. 4) On load, before first paint, read localStorage; if empty use window.matchMedia("(prefers-color-scheme: dark)"). 5) Check contrast: text on background at least 4.5 to 1, buttons at least 3 to 1. Layout of other pages stays unchanged.
