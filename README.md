# Give-code-face

Name: Adrian Sarpong

Cohort: D

Brief I chose: Grade Checker

 **How to run main.py**

1. Install Python 3 from python.org if you don't have it.
2. Open a terminal in this folder.
3. Run `python main.py` (or `python3 main.py` on Mac and Linux).
4. Type the student's name, then each course name and its score when asked.

**Link to Live app:**
[Open the live app](https://atony-coder.github.io/Give-code-face/)


 **Rules (same in main.py and the app)**

- Letter grades: A is 80-100, B is 70-79, C is 60-69, D is 50-59, F is below 50.
- Each course shows Pass if the score is 50 or above, otherwise Fail.
- The verdict is Pass if the average of the three scores is 50 or above, otherwise Fail.
- A score below 0 or above 100 shows "Invalid score. Enter a value between 0 and 100."

 **Test table**

Each row uses three course scores. Output lines are in the order the app prints them.

| Tests | Inputs | Python Output (run in VS Code) | App Output |
|-------|--------|--------------------------------|------------|
| Normal | 70-Math. 85-History. 60-Japanese | Math: B - Pass. History: A - Pass. Japanese: C - Pass. Average: 71.6. Verdict: Pass |Math: B - Pass. History: A - Pass. Japanese: C - Pass. Average: 71.6. Verdict: Pass |
| Boundary | 50-Sociology. 50-Literature. 50-Algebra. | Sociology: D - Pass. Literature: D - Pass. Algebra: D - Pass. Average: 50.0. Verdict: Pass | Sociology: D - Pass. Literature: D - Pass. Algebra: D - Pass. Average: 50.0. Verdict: Pass |
| Just below the boundary | 49-Meteorology. 49-Intro to Business. 49-Cognitive Science. | Meteorology: F - Fail. Intro to Business: F - Fail. Cognitive Science: F - Fail. Average: 49.0. Verdict: Fail | Meteorology: F - Fail. Intro to Business: F - Fail. Cognitive Science: F - Fail. Average:49.0. Verdict: Fail |
| Mixed | 48-Architecture. 98-Chemistry. 75-Biology. | Architecture: F - Fail. Chemistry: A - Pass. Biology: B - Pass. Average: 73.6. Verdict: Pass | Architecture: F - Fail. Chemistry: A - Pass. Biology: B - Pass. Average: 73.6. Verdict: Pass |
| Bad input | -5, 80, 90 | Invalid score. Enter a value between 0 and 100. | Invalid score. Enter a value between 0 and 100. |

 **Reflection**

1.	I could recognize my letter grade chain, the 50-pass mark, the average, the final verdict, and the invalid score check. What changed was my code asks one question at a time, but app shows all the fields at once and has you click Show results. 
2.	My code and the app matched on my test inputs, including -5. 
3.	The AI added dark mode, and a report-card layout that I didn't ask for; they were unnecessary but harmless. 
4.	Students could use it, but I'd first round the average to zero decimal places and let users add more courses.

