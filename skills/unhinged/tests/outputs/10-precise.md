# Test 10, b) after a precision reframe pass

## Prompt

Write a plan for a single-page quiz about world capitals. Scope: 10 questions per round, multiple choice with 4 options, one page of HTML, CSS, and JavaScript. Steps: 1) store 30 country and capital pairs in an array, 2) pick 10 at random, 3) for each question show 4 options with one correct answer, 4) show immediate right or wrong feedback, 5) show a score at the end with a play again button. List the functions and give about 200 words.

## Output

Files: index.html with a quiz container, style.css, quiz.js. Data: const PAIRS = [{country, capital}, ... 30 items]. Functions: shuffle(list); pickQuestions(n) returns 10 random pairs; makeOptions(pair) returns the correct capital plus 3 random other capitals, shuffled; render(question) draws the country and four buttons; answer(choice) marks right or wrong, disables buttons, adds 1 to the score on a correct one; next() goes to the next question or shows the result; showResult() shows score out of 10 and a Play again button that calls start(). Check that no option repeats.
