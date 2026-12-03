# Eureka TEKS Lookup for Teachers · Dallas ISD Math

The teacher and campus version of the coordinators' Eureka TEKS chart (`MayraBT/Eureka_DOT_CHART`), Kindergarten through Grade 5.

**What's in it:** every Eureka Math TEKS Edition lesson (supplemental lessons and lessons the district calendar skips included) with the TEKS its Teacher Edition lists for it, and a link to that lesson's Teacher Edition pages; By standard (student expectation, vocabulary in English and Spanish, vertical alignment, released STAAR items with Texas percents); Teaching moves; and the Full grid.

**Dot chart, Kindergarten–Grade 5:** each lesson was read in its Teacher Edition (Concept Development, Problem Set and Exit Ticket; fluency warm-ups not counted). Grades 1–5: ● means the lesson's Exit Ticket assesses the TEKS; ○ means students use it in the lesson but the Exit Ticket does not assess it. Kindergarten (only 34 of 154 lessons have an Exit Ticket): ● means students do it on their own on the Problem Set; ○ means they practice it in the lesson only. A "Why" line under each lesson gives the evidence. Judgments are in `build/dot_marks/` (one file per grade and module). Build with `DOTGRADES=K12345 python3 build/te_teacher.py index.html --dots`, and run `python3 build/help_why.py index.html teacher` after the other patches.

**Independent of the IPC:** lesson TEKS come only from the Teacher Editions (each module's Overview of Module Topics and Lesson Objectives, and the Supplement Overview). No IPC pacing, calendars, dates or Dallas ISD STAAR results. Built with `TE_ONLY=1 DOTS=1 python3 build_data.py && TE_ONLY=1 python3 assemble.py`, then `teacherize.py out/index_te.html index.html eureka` and `te_teacher.py index.html --dots`.

**Course lock:** Every view stays on the course chosen in the dropdown: run `python3 build/course_lock.py index.html` after any rebuild (safe to run twice). Teaching moves lists only the course's standards with a plain Builds on / Leads to line; Vertical alignment and Performance across grade bands show other codes as labels, not links.

**STAAR performance focus:** STAAR performance with a TEKS selected shows only that TEKS, then Vertical performance with a Taught in line (lessons by course) under each related standard: run `python3 build/perf_focus.py index.html` after `course_lock.py`.

Teaching moves are suggestions, not a complete list, and not a checklist for evaluating teacher instruction or performance.

## Updating
This page is generated from the coordinator version. After any change there:

```
python3 build/teacherize.py ../Eureka_DOT_CHART/index.html index.html eureka
cp -r ../Eureka_DOT_CHART/items .
```
Then test (`build/test_teacher.js`, with a local server on port 8770 serving the parent folder) and push.

Sources: lead4ward IQ Tool (released STAAR items and Texas percents), lead4ward TEKS Scaffold and Academic Vocabulary, 19 TAC §111 (TEKS), Eureka Math TEKS Edition Teacher Editions (lessons and lesson TEKS). Lesson PDFs: Math Department (All) › Eureka individual lesson files › Grade › Module.

Bridge: run `python3 build/bridge.py index.html eureka teacher` last. Codes from the other tool's grades in Vertical alignment and Teaching moves get an "Carnegie lookup tool ↗" link that opens the standard in the other tool (new tab, same audience).

Item cards: `python3 build/item_taught.py index.html` (after `perf_focus.py`, before `bridge.py`) adds a "Where … is taught" line under each item in Items across grade bands.

Teacher tools link only to teacher tools (bridge.py uses the Carnegie_Teacher URL); never add a link to a coordinator tool here.

**Just lessons:** the teacher tool never refers to IPCs, scope and sequence, YAGs or pacing. Run `python3 build/teacher_clean.py index.html eureka` as the last step of every rebuild; it removes the leftover wording (see the script's notes).

**Never a 'no lesson' note:** `python3 build/teacher_neutral.py index.html eureka` (after teacher_clean.py). When no lesson in the grade has a standard, Where it is taught shows where it is taught in other grades and related lessons instead.

**Spanish sentence stems:** `python3 build/es/eureka_es.py index.html` adds the Spanish version under each student sentence stem in Teaching moves (`build/es/stems_es.json`, 1,079 stems). Eureka only.

**Spanish probing questions:** `python3 build/es/eureka_pq_es.py index.html` (after eureka_es.py) adds the Spanish version under each Assessing and Advancing question, Tiers 1–3 (`build/es/pq_es.json`, 2,883 questions, tú). Tier 3 support moves stay in English. Eureka only.

**Across grades (By standard):** `python3 build/ladder.py index.html eureka` (after course_lock.py, before bridge.py) replaces Vertical alignment and the Across grades/courses table with one ladder: each grade's related standards and the lessons that teach them, with Teacher/TIG links that open in a new tab. No Open buttons, no Follow lens.

## Guided tour

The guided tour of both teacher tools lives in its own repository, `MayraBT/Math_TEKS_Lookup_Tour` (https://mayrabt.github.io/Math_TEKS_Lookup_Tour/). `tour/index.html` here only redirects old links to it.

**CRA diagrams:** `python3 build/cra_vis.py index.html g3` (last step, on a build without an older cra-vis block) adds, under Concrete / Representational / Abstract in Teaching moves, a diagram drawn in code (SVG, no publisher content), a worked example and a printable student template. Diagram types are in `build/cra/cra_lib.js`; per-standard content in `build/cra/cra_<grade>.js` (Grade 3 so far). Fractions are always stacked.
