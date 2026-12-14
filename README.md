# Learn Python → Crack the Coding Interview

A step-by-step course you work through in VSCode. You start at Python basics and finish on real interview problems
from *Cracking the Coding Interview* (CtCI, 6th edition). A checker grades every exercise, so you always know
whether your answer is right.

> 📕 **Your book:** `~/Downloads/Cracking the Coding Interview_ 189 Programming Questions and Solutions.pdf`
> Page numbers below are **PDF page numbers**, the ones your PDF viewer shows. They aren't the numbers printed on
> the pages. In macOS Preview, press `Cmd+Option+G` to jump to a page.

---

## How to use it (read once)

1. **Open a lesson.** In the Explorer on the left, open `lessons/01_hello_python.py`.
2. **Read it from top to bottom.** Lines starting with `#` are explanations.
3. **Run it.** Click the **▶** button in the top-right corner and watch the output in the terminal at the bottom.
   Change the examples and run them again. Experimenting is how you learn.
4. **Do the exercises** at the bottom of the file. Replace each `...` or `pass` with your own code.
5. **Check your work** by pressing **`Cmd+Shift+B`**.
   - ✔ green: correct
   - ✘ red: wrong, with an explanation of what you returned and what was expected
   - ○ grey: not started yet
6. When a lesson says **🎉 Lesson complete!**, open the next file.

**See your overall progress:** open a terminal (``Ctrl+` ``) and type `python3 check.py`.
**Stuck for more than 20 minutes?** Peek at `solutions/` (same file names). Read the solution, close it, then write
your own answer from memory. That's the part where you actually learn.

---

## The roadmap

### Part 1: Python from zero (lessons 01–11)
You don't need the book for this part. These lessons give you the Python you'll use for every problem in it.

| # | Lesson | You'll learn |
|---|--------|--------------|
| 01 | `01_hello_python.py` | print, variables, running code |
| 02 | `02_numbers_and_math.py` | int/float, `//` and `%` (used constantly), types |
| 03 | `03_strings.py` | indexing, slicing, string methods, `ord()`/`chr()` |
| 04 | `04_functions.py` | `def`, parameters, **return vs print** |
| 05 | `05_conditions.py` | if/elif/else, and/or/not, FizzBuzz |
| 06 | `06_loops.py` | for, while, range, the accumulator pattern |
| 07 | `07_lists.py` | Python's arrays, two pointers, grids, comprehensions |
| 08 | `08_dicts_and_sets.py` | **hash tables**: counting, grouping, the famous Two Sum |
| 09 | `09_tuples_and_sorting.py` | unpacking, zip, sorting with `key=`, anagrams |
| 10 | `10_errors_and_debugging.py` | reading tracebacks, try/except, **the VSCode debugger** |
| 11 | `11_classes.py` | classes and objects, then nodes that point to other nodes |

### Part 2: Thinking like an interviewer (lesson 12)

| # | Lesson | Read in the book |
|---|--------|------------------|
| 12 | `12_big_o.py` | **VI. Big O**, PDF p. 58 (most important chapter) · **VII. Technical Questions**, PDF p. 72 |

### Part 3: The CtCI interview chapters (lessons 13–20)
For each lesson: **read the chapter intro in the book first**, solve the exercises in the lesson file, check them,
then compare with the book's solution.

| # | Lesson | Chapter intro + questions | Book solutions |
|---|--------|---------------------------|----------------|
| 13 | `13_ctci_ch1_arrays_strings.py` | Ch 1, PDF p. 100 | PDF p. 204 |
| 14 | `14_ctci_ch2_linked_lists.py` | Ch 2, PDF p. 104 | PDF p. 220 |
| 15 | `15_ctci_ch3_stacks_queues.py` | Ch 3, PDF p. 108 | PDF p. 239 |
| 16 | `16_ctci_ch4_trees_graphs.py` | Ch 4, PDF p. 112 | PDF p. 253 |
| 17 | `17_ctci_ch5_bit_manipulation.py` | Ch 5, PDF p. 124 | PDF p. 288 |
| 18 | `18_ctci_ch8_recursion_dp.py` | Ch 8, PDF p. 142 | PDF p. 354 |
| 19 | `19_ctci_ch10_sorting_searching.py` | Ch 10, PDF p. 158 | PDF p. 408 |
| 20 | `20_ctci_mixed_practice.py` | Ch 16, PDF p. 193 · Ch 17, PDF p. 198 | PDF p. 474 · 542 |

The book's **hints** start on PDF p. 664. Try a hint before you look at a full solution.

**Note: the book's code is in Java.** Every lesson file explains how the Java ideas map to Python. Copy the book's
*approach*, not its syntax.

### After you finish
- Return to the book chapters and solve the problems the lessons skipped. Make a new file in `lessons/` and test it
  with your own `assert` statements.
- Chapter 7 *Object-Oriented Design* (PDF p. 137) and Chapter 9 *System Design* (PDF p. 149) are discussion
  chapters. Read them closer to interview time.
- Read the non-coding chapters too: I–V (PDF p. 16–57) and VIII *The Offer and Beyond* (PDF p. 94).

---

## Suggested pace

| Weeks | Lessons | Daily habit |
|-------|---------|-------------|
| 1–2 | 01–06 | about one lesson per day |
| 3 | 07–11 | redo any exercise that felt shaky |
| 4 | 12 | read the Big O chapter twice |
| 5–10 | 13–20 | about one chapter per week, 2–3 problems per day |

Solve each interview problem **out loud** and on paper before you type anything. Real interviews work that way.

---

## Keyboard cheat sheet (Mac)

| Action | Keys |
|--------|------|
| Check the current lesson | `Cmd+Shift+B` |
| Run the current file | ▶ button (top right) |
| Debug with breakpoints | `F5`, then `F10` (step over), `F11` (step into), `Shift+F5` (stop) |
| Show/hide the terminal | ``Ctrl+` `` |
| Comment/uncomment lines | `Cmd+/` |
| Jump to a function | `Cmd+Shift+O` |
| See a function's help | hover over its name |
| Stop a stuck program | click in the terminal, then `Ctrl+C` |

---

## What's in this folder

```
learn-python/
├── README.md        ← you are here
├── check.py         ← the grader (Cmd+Shift+B runs it)
├── lessons/         ← YOUR files: read, run, edit these
├── solutions/       ← reference answers (try first!)
├── checks/          ← the tests the grader runs (you don't need to edit these)
└── .vscode/         ← makes Cmd+Shift+B, F5 and the ▶ button work
```

**Want to redo a lesson from scratch?** Untouched copies of every lesson are kept in the hidden `.backup/lessons/`
folder. In the terminal, type `cp .backup/lessons/13_ctci_ch1_arrays_strings.py lessons/practice_13.py` to get a fresh
copy to practice on again in a week. Spaced repetition works.
