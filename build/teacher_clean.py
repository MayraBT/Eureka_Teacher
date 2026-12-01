"""Teacher tools: no references to IPCs, scope and sequence, YAGs or pacing - just lessons.

usage: python3 teacher_clean.py index.html carnegie|eureka   (edits in place; safe to run twice; run last)

Carnegie teacher: drops the "SMC 3 response day" key item and the Calendar sentence in the Grade 8 sources;
the ◇ topic tags read "TEKS listed for this lesson's topic" (no YAG name).
Eureka teacher: drops the module "Scope & Sequence TEKS" line, the Scope & Sequence item in "How it is
addressed", the "Scope & Sequence lists it" sentence, the pacing sentence in the sources, and the calendar
notes kept in the course data.
"""
import sys, re
f, tool = sys.argv[1], sys.argv[2]
s = open(f).read()
MARK = '/* teacher-clean */'
if MARK in s: print('teacher_clean', f, 'already'); sys.exit()
fails = []
def rep(old, new, need=True):
    global s
    if old not in s:
        if need: fails.append(old[:70])
        return
    s = s.replace(old, new)
if tool == 'carnegie':
    rep("""${g6||al?'':'<span><i class="when re">revisited</i>SMC 3 response day</span>'}""", "")
    rep("Y:'Listed for the topic on the 2026-27 YAG'", "Y:'TEKS listed for this lesson’s topic'")
    rep("""<span><i class="dot Y"></i>listed for the topic on the 2026-27 YAG</span>""", """<span><i class="dot Y"></i>TEKS listed for this lesson’s topic</span>""")
    s, n = re.subn(r"Topic TEKS from the [^(`]*? \(◇\) are added to every lesson of a topic when no lesson in that topic already carries them\.",
                   "◇ marks TEKS listed for a lesson’s topic; they appear on every lesson in that topic.", s)
    if n != 2: fails.append(f'YAG source notes ({n})')
    rep(" Algebra I lessons after STAAR appear on the Calendar only.", "")
else:
    rep("function ssLine(m){", "function ssLine(m){ return ''; }\nfunction ssLine_unused(m){")
    rep("  if(ms.length) items.push(`<li><b>Scope &amp; Sequence:</b>", "  if(false) items.push(`<li><b>Scope &amp; Sequence:</b>")
    rep("function ssModsFor(code){", "function ssModsFor(code){ return ''; }\nfunction ssModsFor_unused(code){")
    rep("  This teacher version leaves out pacing calendars and district results.`", "`")
    rep(" This teacher version leaves out pacing calendars and district results.`", "`", need=False)
    s, n = re.subn(r'"notes":\[(?:"(?:[^"\\]|\\.)*"(?:,)?)*\],', '', s)
    rep('title="Lesson TEKS are not in the Q3 calendar; lesson TEKS come with the planning calendar"', 'title=""', need=False)
s = s.replace('</script>', MARK + '</script>', 1)
open(f, 'w').write(s)
print('teacher_clean', f, 'missing ' + str(fails) if fails else 'ok')
