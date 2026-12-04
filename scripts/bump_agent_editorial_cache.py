from pathlib import Path
p=Path(__file__).resolve().parents[1]/'classic.html'
s=p.read_text()
old='deep-library.json?v=javascript-real-pages'
new='deep-library.json?v=agent-editorial-20261202'
assert old in s
p.write_text(s.replace(old,new))
