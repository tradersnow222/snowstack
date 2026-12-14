# Test 05, a) plain as written

## Prompt

Add a dark mode toggle to the settings page.

## Output

To add dark mode, define your colors as CSS variables, such as background and text, and set different values for a dark class on the body. Add a toggle switch to the settings page. When it changes, add or remove the dark class on the body. Save the choice in local storage so it is still there on the next visit. When the page loads, read that value and apply it. If there is no saved value, you can use the system preference with a media query. Check that every page still looks right, especially buttons and form fields, and that text stays easy to read in both modes.
