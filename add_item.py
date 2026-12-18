#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insert the sequences video (math6) between determinants (math4) and limits (math5)."""
import sys, os, re

TITLE = "المتواليات العددية والهندسية"
EXCERPT = "شرح المتواليات العددية والهندسية بالمصري: المتوالية العددية والفرق الثابت، الهندسية والأساس، الهندسية اللانهائية، وتطبيقاتها في الفلوس والاستثمار."
DATE = "18 ديسمبر 2026"
dur_str = sys.argv[1]        # "6:55"
size_mb = sys.argv[2]        # "34.2"

root = os.path.dirname(os.path.abspath(__file__))

# ---------- index.html ----------
p = os.path.join(root, "index.html")
s = open(p, encoding="utf-8").read()
assert 'math6' not in s, "math6 already in index"

new_item = ('    <a class="item" href="watch/math6.html"><div class="num">5</div><div class="thumb">'
            f'<img src="posters/math6.jpg" alt="{TITLE}" loading="lazy"><div class="play"><span>▶</span></div>'
            f'<div class="dur">{dur_str}</div></div><div class="body"><h3>{TITLE}</h3>'
            f'<p class="excerpt">{EXCERPT}</p><div class="meta"><span class="chip hot">Video Overview</span>'
            f'<span class="chip">{DATE}</span><span class="chip" dir="ltr">{dur_str}</span></div></div></a>\n')

# renumber math5 (was 5) to 6
s = s.replace('<a class="item" href="watch/math5.html"><div class="num">5</div>',
              '<a class="item" href="watch/math5.html"><div class="num">6</div>')
# insert before math5 item
marker = '    <a class="item" href="watch/math5.html">'
i = s.index(marker)
s = s[:i] + new_item + s[i:]
open(p, "w", encoding="utf-8").write(s)

# ---------- watch/math6.html from math4 template ----------
tpl = open(os.path.join(root, "watch", "math4.html"), encoding="utf-8").read()
t = tpl
t = t.replace("رياضيات الأعمال: المحددات", TITLE)
t = t.replace("شرح المحددات خطوة بخطوة بالمصري.", EXCERPT)
t = t.replace("math4", "math6")
t = t.replace("8:03", dur_str)
t = t.replace("10 ديسمبر 2026", DATE)
t = t.replace("19.7 ميجا", f"{size_mb} ميجا")
t = t.replace("4 من 5", "5 من 6")
# pager: prev -> math4 (المحددات), next -> math5 (النهايات)
t = t.replace('<a class="btn" href="math3.html">‹ الفيديو اللي قبله: الرياضيات: التفاضل والربح</a>',
              '<a class="btn" href="math4.html">‹ الفيديو اللي قبله: رياضيات الأعمال: المحددات</a>')
t = t.replace('<a class="btn" href="math5.html">الفيديو اللي بعده: النهايات: رياضيات الأعمال ›</a>',
              '<a class="btn" href="math5.html">الفيديو اللي بعده: النهايات: رياضيات الأعمال ›</a>')
open(os.path.join(root, "watch", "math6.html"), "w", encoding="utf-8").write(t)

# ---------- math5.html: crumbs 6 من 6, pager prev -> math6 ----------
p5 = os.path.join(root, "watch", "math5.html")
s5 = open(p5, encoding="utf-8").read()
s5 = s5.replace("5 من 5", "6 من 6")
s5 = s5.replace('<a class="btn" href="math4.html">‹ الفيديو اللي قبله: رياضيات الأعمال: المحددات</a>',
                f'<a class="btn" href="math6.html">‹ الفيديو اللي قبله: {TITLE}</a>')
open(p5, "w", encoding="utf-8").write(s5)

# ---------- math4.html: pager next -> math6 ----------
p4 = os.path.join(root, "watch", "math4.html")
s4 = open(p4, encoding="utf-8").read()
s4 = s4.replace('<a class="btn" href="math5.html">الفيديو اللي بعده: النهايات: رياضيات الأعمال ›</a>',
                f'<a class="btn" href="math6.html">الفيديو اللي بعده: {TITLE} ›</a>')
open(p4, "w", encoding="utf-8").write(s4)
print("ok: index + math6 + math4/math5 links updated")
