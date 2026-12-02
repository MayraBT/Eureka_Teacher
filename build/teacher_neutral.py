"""Teacher tools: never say a standard has no lesson; show where it is taught instead.

usage: python3 teacher_neutral.py index.html carnegie|eureka   (edits in place; safe to run twice; run after teacher_clean.py)

- Where it is taught (By standard): when no lesson in the course has the standard, the section lists where the
  standard is taught in the other grades/courses of this tool and the lessons in this course for related
  standards in the same strand. With neither, it says nothing.
- By lesson highlight bar: no "no lesson carries" wording.
- Standards without lessons look like every other standard (no greyed-out chips).
- Item cards and Taught in lines: when a related standard has no lesson, the line is left out.
- Eureka: "other grade" instead of "other course"; no "(Q1–Q3)" in Across grades.
"""
import sys, re
f, tool = sys.argv[1], sys.argv[2]
s = open(f).read()
MARK = '/* teacher-neutral */'
if MARK in s: print('teacher_neutral', f, 'already'); sys.exit()
fails = []
def rep(old, new, count=1):
    global s
    if old not in s: fails.append(old[:70]); return
    s = s.replace(old, new, count)

# 1. Where it is taught, no lesson in this course
m = re.search(r"  if\(!hits\.length\)\{\n    html\+=`<p class=\"empty\">No .*?</p>`;\n  \} else \{", s, re.S)
if not m: fails.append('no-hits branch')
else:
    s = s[:m.start()] + "  if(!hits.length){\n    html+=whereElse(s.code);\n  } else {" + s[m.end():]
# 2. highlight bar
rep(":`no lesson in ${esc(COURSE.name)} carries ${code}.`}", ":`open By standard for where ${code} is taught.`}")
# 4. Taught in lines with no lesson: leave out
rep("if(!G.length) return `<li class=\"vtl\"><span class=\"qs\">Taught in: not tagged to a lesson in any course in this tool</span></li>`;", "if(!G.length) return '';")
rep("if(!G.length) return `<p class=\"vit none\">Taught in: not tagged to a lesson in any course in this tool</p>`;", "if(!G.length) return '';")
UNIT = 'grade' if tool == 'eureka' else 'course'
if tool == 'eureka':
    rep(" <span class=\"qs\">other course</span>", " <span class=\"qs\">other grade</span>", 2)
    rep(" and where each grade teaches them in Eureka (Q1–Q3).</p>", " and where each grade teaches them in Eureka.</p>")
    rep("${!BY_STD.get(s.code).length&&ssFocusOf(COURSE,[s.code]).length?' · module focus; see How it is addressed':''}", "")
helper = MARK + r'''
function whereElse(code){
  /* where the standard is taught elsewhere in this tool, and related lessons in this course; never a "no lesson" note */
  const out=[];
  const G=(typeof vpCourseLessons==='function'?vpCourseLessons(code):[]).filter(g=>!g.ks.includes(COURSE.key));
  if(G.length) out.push(`<p class="note"><b>${code}</b> is taught in ${G.map(g=>esc(g.names.join(' · '))).join(' and ')}:</p>`+G.map(g=>`<ul class="welse">${g.ls.slice(0,8).map(x=>`<li><i class="dot ${x.kind}"></i>${esc(x.L.title)} <span class="qs">${esc(g.names[0])} · ${x.L.id.replace(/\./g,'·')}</span></li>`).join('')}${g.ls.length>8?`<li class="qs">and ${g.ls.length-8} more</li>`:''}</ul>`).join(''));
  const rel=[...familyOf(code)].filter(c=>c!==code&&STD.has(c)&&(BY_STD.get(c)||[]).length);
  if(rel.length){ const seen=new Set(), ls=[];
    for(const c of rel) for(const h of BY_STD.get(c)){ if(seen.has(h.L.id)) continue; seen.add(h.L.id); ls.push({L:h.L,c}); }
    ls.sort((a,b)=>a.L.m-b.L.m||(a.L.t||0)-(b.L.t||0)||a.L.l-b.L.l);
    out.push(`<p class="note">Lessons in ${esc(COURSE.name)} for related standards in the same strand:</p><ul class="welse">${ls.slice(0,8).map(x=>`<li><button class="lk" data-id="${x.L.id}">${esc(x.L.title)}</button> <span class="qs">${x.L.id.replace(/\./g,'·')} · ${x.c}</span></li>`).join('')}${ls.length>8?`<li class="qs">and ${ls.length-8} more</li>`:''}</ul>`); }
  return out.join('');
}
'''
s = s.replace('</script>', helper + '</script>', 1)
# lesson buttons inside whereElse open in By lesson (delegated)
s = s.replace('</script>', "document.addEventListener('click',e=>{ const b=e.target.closest('.welse button.lk'); if(b) openLesson(b.dataset.id); });\n</script>", 1)
css = '''
  /* teacher-neutral: every standard looks alike; where it is taught elsewhere */
  .chip.none,.chip.ssonly{opacity:1}
  ul.welse{margin:4px 0 10px 18px;padding:0;font-size:14px}
  ul.welse li{margin:3px 0}
  ul.welse i.dot{margin-right:6px}
</style>'''
s = s.replace('</style>', css, 1)
open(f, 'w').write(s)
print('teacher_neutral', f, 'missing ' + str(fails) if fails else 'ok')
