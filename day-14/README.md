# Day 14: Dashboard and report

What I built: ...

What it printed: ...

What I learned: ...

![output](output_day14.png)

> How: open Day 14 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day14.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Put it together in one page
- Filter by branch
- Report with 3 actions

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-data` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-data.git` (first time only), then `%cd cbc-internship-data` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p project day-14` (it is fine if it is already there).
3. Make the file `project/dashboard.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== project/dashboard.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `project/dashboard.py`. Colab: start a new cell with the line `%%writefile project/dashboard.py`, paste the script under it and run the cell.
4. Make the file `day-14/test_dashboard.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== day-14/test_dashboard.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `day-14/test_dashboard.py`. Colab: start a new cell with the line `%%writefile day-14/test_dashboard.py`, paste the script under it and run the cell.
5. Run it from the repo folder: `python day-14/test_dashboard.py`. To see it in the browser run `streamlit run project/dashboard.py` and open the address it prints (http://localhost:8501), stop it with Ctrl + C. Colab: `!python day-14/test_dashboard.py`.
6. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day14.png`.
7. Write project/REPORT.md with 3 actions for the placement officer.
8. Finish `day-14/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day14.png` and add the line `![output](output_day14.png)`.
9. Save it on GitHub: `git add .` then `git commit -m "Day 14: Dashboard and report"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
10. Open https://github.com/<your-username>/cbc-internship-data/tree/main/day-14 and check your files are there. Copy that address, paste it in the Day 14 box below and press Send. Day 15 opens at once.
11. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-data` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Build project/dashboard.py (students, placement rate, average salary, two charts, branch filter) and a report with 3 actions.

## Run
```
python day-14/test_dashboard.py   (or: streamlit run project/dashboard.py)
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
