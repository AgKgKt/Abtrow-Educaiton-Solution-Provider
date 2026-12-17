from pathlib import Path
from html import escape
import json
data=json.load(open('visa.json'))
for m,lang in enumerate(['','my/']):
 root=Path('dist')/lang
 templates=''
 label=['Visa applications & embassy links','ဗီဇာလျှောက်ရန်နှင့် သံရုံးလင့်ခ်များ'][m]
 for country,entry in data.items():
  links=''.join(f'<a href="{escape(row[2])}" target="_blank" rel="noopener noreferrer">{escape(row[m])} ↗</a>' for row in entry[2])
  content=f'<h3>{label}</h3><p>{escape(entry[m])}</p><div>{links}</div>'
  templates+=f'<template id="visa-{country}"><div class="visalinks">{content}</div></template>'
  folder=root/('study-in-'+country)
  for page in folder.rglob('index.html'):
   s=page.read_text()
   main=page.parent==folder
   anchor='#visa-links' if main else '/'+lang+folder.name+'/#visa-links'
   shortcut=f'<a class="visaquick" href="{anchor}">{label} ↓</a>'
   if main:
    if country=='thailand': pos=s.index('</section></main>')
    elif country=='hungary':pos=s.index('</section><section id="courses">')
    else:pos=s.rindex('<h2',0,s.index('<form id="filters">'))
    s=s[:pos]+'<div class="visalinks" id="visa-links">'+content+'</div>'+s[pos:]
   if country!='thailand':s=s.replace('</section></div>',shortcut+'</section></div>',1)
   page.write_text(s)
 page=root/'index.html'
 page.write_text(page.read_text().replace('<script src="/costs.js">',templates+'<script src="/costs.js">'))
