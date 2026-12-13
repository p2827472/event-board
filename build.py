import json,sys
d=open('events.json',encoding='utf-8').read();json.loads(d)
t=open('template.html',encoding='utf-8').read()
open('index.html','w',encoding='utf-8').write(t.replace('__DATA__',d.replace('</','<\\/')))
