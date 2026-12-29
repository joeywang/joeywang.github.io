import sys, re, os, json, collections, yaml
root = sys.argv[1]
CANON = set("rails ruby postgresql mysql redis sidekiq docker kubernetes devops ci github-actions testing debugging performance database security linux networking aws gcp ai llm agents mcp local-llm hermes automation react javascript android nginx ssh git jekyll productivity career".split())
CATS = {"Engineering","DevOps","Rails","Database","AI","Security","Notes"}
BANNED = r"\b(delve|delves|delving|crucial|robust|seamless|seamlessly|leverage|leveraging|leverages|landscape|elevate|game-changer|game changer|it's important to note|let's dive in|happy coding|in today's|whether you're a beginner|comprehensive|unleash\w*|demystif\w*|deep dive|mastering|ultimate)\b"
FILLER = r"\b(very|really|simply|easily|effectively|basically|actually|essentially)\b"
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2705\u274C]")
issues = collections.defaultdict(list); rows=[]
tagc = collections.Counter(); catc=collections.Counter(); titles=collections.defaultdict(list)
for fn in sorted(os.listdir(root)):
    p=os.path.join(root,fn); t=open(p,encoding='utf-8').read()
    m=re.match(r"---\n(.*?)\n---\n(.*)",t,re.S)
    if not m: issues['no_frontmatter'].append(fn); continue
    try: fm=yaml.safe_load(m.group(1)) or {}
    except Exception as e: issues['bad_yaml'].append(fn); continue
    body=m.group(2)
    # strip code
    fences=re.findall(r"^(```+|~~~+)(.*)$",body,re.M)
    opens=[f for i,f in enumerate(fences) if i%2==0]
    if len(fences)%2: issues['unbalanced_fence'].append(fn)
    nolang=sum(1 for f in opens if not f[1].strip())
    prose=re.sub(r"^(```+|~~~+).*?^\1\s*$","",body,flags=re.S|re.M)
    prose=re.sub(r"`[^`\n]*`","",prose)
    zh=len(re.findall(r"[\u4e00-\u9fff]",prose))
    words=len(re.findall(r"[A-Za-z0-9'’-]+",prose))
    lang='zh' if zh>words*0.5 and zh>200 else 'en'
    title=str(fm.get('title',''));desc=fm.get('description');tags=fm.get('tags');cats=fm.get('categories')
    titles[title.lower()].append(fn)
    if not title: issues['title_missing'].append(fn)
    if len(title)>65: issues['title_long'].append(f"{fn} ({len(title)})")
    if re.search(r"mastering|comprehensive|ultimate|unleash|demystif|deep dive|complete guide|everything you need",title,re.I): issues['title_inflated'].append(f"{fn}: {title}")
    if not desc: issues['desc_missing'].append(fn)
    else:
        d=len(str(desc))
        if lang=='en' and (d<120 or d>165): issues['desc_len'].append(f"{fn} ({d})")
    if isinstance(tags,str): tags=[tags]
    if not tags: issues['tags_missing'].append(fn)
    else:
        if not 3<=len(tags)<=6: issues['tags_count'].append(f"{fn} ({len(tags)})")
        for tg in tags:
            tg=str(tg); tagc[tg]+=1
            if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*",tg): issues['tag_not_kebab'].append(f"{fn}: {tg}")
    if isinstance(cats,str): cats=[cats]
    if not cats: issues['cats_missing'].append(fn)
    else:
        for c in cats:
            catc[str(c)]+=1
            if str(c) not in CATS: issues['cat_noncanon'].append(f"{fn}: {c}")
        if len(cats)>2: issues['cats_count'].append(fn)
    fd=str(fm.get('date',''))[:10]
    if fd and fd!=fn[:10]: issues['date_mismatch'].append(f"{fn} vs {fd}")
    extra=set(fm)-{'title','date','description','tags','categories','layout','author','image','pin','math','mermaid','toc','comments','lang','last_modified_at','permalink','render_with_liquid','media_subpath'}
    if extra: issues['extra_keys'].append(f"{fn}: {sorted(extra)}")
    n=prose.count('—')
    if n: issues['em_dash'].append(f"{fn} ({n})")
    b=re.findall(BANNED,prose,re.I)
    if b: issues['banned'].append(f"{fn}: {dict(collections.Counter(x.lower() for x in b))}")
    heads=re.findall(r"^(#{1,6})\s+(.*)$",prose,re.M)
    if any(h[0]=='#' for h in heads): issues['h1_body'].append(fn)
    for h in heads:
        if re.fullmatch(r"(introduction|conclusion|key takeaways|summary|final thoughts|wrapping up|overview|best practices|takeaways|in conclusion|tl;dr|结论|总结|引言|前言)\W*",h[1].strip(),re.I): issues['scaffold_heading'].append(f"{fn}: {h[1]}")
        if EMOJI.search(h[1]): issues['emoji_heading'].append(f"{fn}: {h[1]}")
    if EMOJI.search(re.sub(r"^#.*$","",prose,flags=re.M)): 
        c=len(EMOJI.findall(prose)); issues['emoji_body'].append(f"{fn} ({c})")
    if nolang: issues['fence_nolang'].append(f"{fn} ({nolang})")
    fl=len(re.findall(FILLER,prose,re.I))
    paras=[x for x in re.split(r"\n\s*\n",prose) if x.strip() and not x.lstrip().startswith(('#','|','-','*','>','1','<','!'))]
    bullets=len(re.findall(r"^\s*([-*]|\d+\.)\s",prose,re.M))
    bold_bul=len(re.findall(r"^\s*([-*]|\d+\.)\s+\*\*[^*]+\*\*\s*[:：-]",prose,re.M))
    first=len(re.findall(r"\b(I|I'm|I've|my|we|our)\b",prose))
    links=re.findall(r"\]\((/[^)#\s]*|\{%[^)]*%\}|\.\.?/[^)\s]*)",prose)
    imgs=re.findall(r"!\[[^\]]*\]\(([^)\s]+)",body)+re.findall(r"<img[^>]+src=[\"']([^\"']+)",body)
    ext=len(re.findall(r"\]\(https?://",prose))
    size=words+zh
    codelines=sum(len(x.split('\n')) for x in re.findall(r"^(?:```+|~~~+).*?\n(.*?)^(?:```+|~~~+)\s*$",body,re.S|re.M))
    rows.append(dict(fn=fn,lang=lang,size=size,paras=len(paras),bullets=bullets,bold_bul=bold_bul,filler=fl,first=first,heads=len(heads),links=links,imgs=imgs,ext=ext,code=codelines,title=title))
    if size<350: issues['thin'].append(f"{fn} ({size})")
    if size>3500: issues['long'].append(f"{fn} ({size})")
    if size and bullets/ max(1,len(paras)+bullets)>0.7 and bullets>25: issues['bullet_heavy'].append(f"{fn} (bul {bullets}/para {len(paras)})")
    if bold_bul>=10: issues['bold_label_bullets'].append(f"{fn} ({bold_bul})")
    if lang=='en' and first/max(1,size)*1000<2 and size>400: issues['no_first_person'].append(f"{fn} ({first}/{size})")
    if len(heads)>0 and size/len(heads)<70 and len(heads)>12: issues['over_sectioned'].append(f"{fn} ({len(heads)} heads / {size} words)")
    if ext==0 and not links and size>600: issues['no_links'].append(fn)
    if not re.search(r"\S",prose.strip().split('\n')[0] if prose.strip() else ''): pass
    if prose.lstrip().startswith('#'): issues['opens_with_heading'].append(fn)
for t,f in titles.items():
    if len(f)>1: issues['dup_title'].append(str(f))
json.dump(dict(rows=rows),open('/tmp/blog-audit-rows.json','w'))
for k in sorted(issues,key=lambda k:-len(issues[k])):
    v=issues[k]; print(f"\n## {k}: {len(v)}")
    for x in v[:int(sys.argv[2]) if len(sys.argv)>2 else 12]: print("  ",x)
print("\nTAGS noncanon:",[(t,c) for t,c in tagc.most_common() if t not in CANON][:70])
print("singleton tags:",sum(1 for t,c in tagc.items() if c==1),"of",len(tagc))
print("CATS:",catc.most_common())
print("langs:",collections.Counter(r['lang'] for r in rows))
