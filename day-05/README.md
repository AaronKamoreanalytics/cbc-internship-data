# Day 5: Charts that tell a story

What I built: ...

What it printed: ...

What I learned: ...

![output](output_day5.png)

> How: open Day 5 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day5.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Bar to compare, line for time, avoid pie for many parts
- The title states the finding
- Save as PNG for your README

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-data` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-data.git` (first time only), then `%cd cbc-internship-data` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-05` (it is fine if it is already there).
3. Make the file `day-05/charts.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-05/charts.py`. Colab: start a new cell with the line `%%writefile day-05/charts.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-05/charts.py`. Colab: `!python day-05/charts.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day5.png`.
6. Open both PNG files and add them to README with one sentence each.
7. Finish `day-05/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day5.png` and add the line `![output](output_day5.png)`.
8. Save it on GitHub: `git add .` then `git commit -m "Day 5: Charts that tell a story"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
9. Open https://github.com/<your-username>/cbc-internship-data/tree/main/day-05 and check your files are there. Copy that address, paste it in the Day 5 box below and press Send. Day 6 opens at once.
10. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-data` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Make a bar chart of revenue by product and a line chart of revenue by month, each with a title that states the finding.

## Run
```
python day-05/charts.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
