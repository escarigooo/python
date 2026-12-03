# Coding Test 2 preparation

Coding Test 2 is scheduled for **5 December 2026**. The official course plan covers
Weeks 8-13:

1. `while` and `break`;
2. nested loops;
3. list comprehensions;
4. matrices;
5. functions: definition, call, and `return`;
6. functions: parameters and scope.

The latest course archive adds Week 13 exercises, a Week 13 function handout and
study notes, an extra matrices sheet, and a compensation-class sheet. All are now
included in this workspace. See the [complete Test 2 checklist](TODO.md) for every
exercise and the order to tackle them.

## Study order

| Stage | Folder | Goal |
| --- | --- | --- |
| 1 | `01_while_and_break` | Control an unknown number of repetitions safely |
| 2 | `02_nested_loops_and_matrices` | Trace two counters and process every matrix cell |
| 3 | `03_list_comprehensions` | Translate loops into comprehensions and back |
| 4 | `04_matrices` | Copy matrices safely, build grids, and use conditional expressions |
| 5 | `05_functions` | Define and call functions with parameters and `return` |
| 6 | `12_week_13` | Practise function scope, composition, and the new Week 13 handout |
| 7 | `06_complex_practice` | Combine the topics in complete programs |
| 8 | `07_debugging` | Find and explain exam-style faults |
| 9 | `11_write_it_yourself` | Practise writing Python syntax from memory, one file at a time |
| 10 | `10_timed_diagnostic` | Check Weeks 8-12 in 30 minutes |
| 11 | `08_mock_test` | Work on paper under a timer |
| 12 | `09_real_projects` | Rebuild terminal games as optional extra practice |

For a harder, timed exam-style set covering trace, fix, fill-in, and complete
program questions, open the [hard exam-style drills](13_hard_exam_drills/README.md).

For a focused review of the toughest practical class problems (with full line-by-line
solved walkthroughs), see [`HARDEST_PRACTICAL_REVIEW.md`](HARDEST_PRACTICAL_REVIEW.md).
To test yourself on real external problems after finishing a stage, see
[`LEETCODE_MAP.md`](LEETCODE_MAP.md).

## The mastery rule

For every exercise:

1. predict or design the answer on paper;
2. explain every loop using plain language;
3. run the program only after the paper attempt;
4. record the mistake, its cause, and the corrected rule;
5. repeat failed exercises after 1, 3, and 7 days.

Each stage keeps its own `answers/` folder (or `answers.md`) right next to the
exercises. Do not open the answers until two honest attempts have failed. A correct
program is not mastered until you can reproduce it without notes and explain every line.

## Test 2 readiness checkpoint

Before test day, you should be able to do all of the following from memory:

- initialise, test, and update a `while` loop;
- prove why a loop stops and recognise an infinite loop;
- use `break` inside `if` without skipping required work;
- trace nested loops in exact execution order;
- distinguish rows, columns, `m[i]`, and `m[i][j]`;
- reset counters at the correct nesting level;
- build, read, copy (`[row[:] for row in A]`), and mutate nested lists without accidental row aliasing;
- translate a loop with `append()` into a list comprehension and use conditional expressions (`a if cond else b`);
- read double comprehensions from left to right and distinguish flat comprehensions from nested matrix comprehensions;
- filter a comprehension with a final `if`;
- explain list aliasing (`b = a`), in-place mutation (`b += [x]`), and rebinding (`b = b + [x]`, `b = a[:]`);
- define and call functions with positional and keyword arguments;
- distinguish `return` from `print` (and know when a function returns `None`);
- trace local parameter reassignments versus mutations of passed lists or matrices;
- call one function from another and return lists or matrix results;
- explain local and global scope, and why a parameter assignment does not rebind the caller's name.

The [30-minute diagnostic](10_timed_diagnostic/README.md) checks Weeks 8-12; it does
not include Week 13. After it, work through the Week 13 ZIP and handout before taking
the [full mock test](08_mock_test/mock_test.md). Track every item in [TODO.md](TODO.md).
