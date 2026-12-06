"""Rebuild the topic index and check the source references using Python 3."""
import json
import re
from collections import Counter
from pathlib import Path

base = Path(__file__).resolve().parent
data = json.loads((base / "data.json").read_text(encoding="utf-8"))

def keyed(rows):
    by_id = {row["id"]: row for row in rows}
    if len(by_id) != len(rows):
        raise ValueError("Duplicate ID")
    return by_id

sources, units, relations = [keyed(data[k]) for k in ("sources", "units", "relations")]
keyed(data["review"])
triples = set()
cards = base / "cards"
cards.mkdir(exist_ok=True)
types = {"person":"人物","work":"作品","term":"术语","procedure":"工序","concept":"观念","archive":"档案","place":"地点","building":"建筑"}
notes = base / 'readings'
notes.mkdir(exist_ok=True)
reviews = keyed(data['review'])
readings = {x['source']:x for x in data['readings']}
if len(readings) != len(data['readings']):
    raise ValueError('Repeated reading ID')
for sid,n in readings.items():
    src=sources[sid]
    if src['kind'] != '研究论文' or '摘要' in src['access']:
        raise ValueError(sid)
    page=[f"# {sid}　{n['question']}","",f"[{src['citation']}]({src['url']})","","[回到专题索引](../README.md)","","## A　阅读范围","",n['scope'],"","## B　原文定位与转述",""]
    page += [f"- **{loc}**　{claim}" for loc,claim in n['points']]
    page += ["","## C　与已有资料对读","",n['comparison'],"","**证据边界**　"+n['limit'],"","对读材料　"+" · ".join(f"[{i}]({sources[i]['url']})" for i in n['other']),"","## 入库位置",""]
    for uid in n['cards']:
        if sid not in units[uid]['evidence']:
            raise ValueError('Missing evidence in '+uid)
        page.append(f"- [{uid}　{units[uid]['title']}](../cards/{uid}.md)")
    page.extend(["","## 判读记录",""])
    for aid in n['review']:
        a=reviews[aid]
        page.append(f"- {aid}　{a['candidate']}。{a['decision']}。{a['reason']}")
    page.extend(["","由 Codex 辅助摘读与转述，学生复核结果见判读台账。文献全文不随库分发。",""])
    (notes/(sid+'.md')).write_text('\n'.join(page),encoding='utf-8')
def link(unit_id):
    return f"[{unit_id} {units[unit_id]['title']}](cards/{unit_id}.md)"

for r in relations.values():
    key = r["from"],r["predicate"],r["to"]
    if key in triples or r["from"] not in units or r["to"] not in units or r["source"] not in sources or not r["locator"].strip():
        raise ValueError(f"Invalid relation: {r['id']}")
    triples.add(key)

for u in units.values():
    references = re.findall(r"S\d+",u["evidence"])
    if not references or set(references)-sources.keys():
        raise ValueError(f"Missing source: {u['id']}")
    references = list(dict.fromkeys(references))
    lines = [f"# {u['id']}　{u['title']}","",f"主类型　{types[u['type']]}（{u['type']}）","",u["attributes"],"",u["claim"],"",f"**证据定位**　{u['evidence']}","","## 来源",""]
    for sid in references:
        s=sources[sid]
        jump=f" [阅读记录](../readings/{sid}.md)" if sid in readings else ""
        lines.append(f"- {sid}　[{s['citation']}]({s['url']})　{s['locator']}"+jump)
    lines.extend(["","## 关联记录",""])
    for r in relations.values():
        if u['id'] in (r['from'],r['to']):
            lines.append(f"- {r['id']}　[{units[r['from']]['title']}]({r['from']}.md) → {r['predicate']} → [{units[r['to']]['title']}]({r['to']}.md)　{r['source']}，{r['locator']}")
    if not any(u['id'] in (r['from'],r['to']) for r in relations.values()):
        lines.append("本版仅有卡内陈述。")
    (cards / (u['id']+'.md')).write_text('\n'.join(lines)+'\n',encoding='utf-8')

lines=["# 美索不达米亚印章、印记与身份识别","","《设计史论》任务一专题知识库。研究问题是圆柱形制如何使图案进入封缄操作，以及何种证据足以识别印主。","","[建设报告](report.docx) · [首张阅读卡](first-card.docx) · [15类空白模板](reading-template.docx) · [分类原规则](classification-principles.md) · [数据](data.json)","","## 本版规模","",f"{len(sources)} 条来源记录，{len(units)} 个知识元，{len(relations)} 条有向关系。统计仅覆盖本专题。教材图注与同号器物著录可指向同一知识元。","","## 来源目录",""]
lines=lines[:-2]
lines += ['## 论文与教材对读','','三篇论文按正文中的具体段落、图号和页码入库。S03目前只用了公开摘要。以下为阅读记录及原文链接，未收录第三方论文全文。','']
for sid,n in readings.items():
    lines.append(f"- [{sid}　{n['question']}](readings/{sid}.md)　[文献入口]({sources[sid]['url']})")
lines.extend(['','从[印纹块背面痕迹](cards/K20.md)可以追查[乌尔的用印现象](cards/K22.md)，也可以比较尼普尔的[多栓搭钩](cards/K24.md)和[多栓缠绳](cards/K25.md)。[用印者与所有权](cards/K14.md)分开判读。','','## 来源目录',''])
for s in sources.values():
    lines.append(f"- **{s['id']}**　[{s['citation']}]({s['url']})　{s['locator']} {s['note']}")
lines.extend(["","## 知识卡","","| 编号及名称 | 类型 |","|---|---|"])
for u in units.values():
    lines.append(f"| {link(u['id'])} | {types[u['type']]} |")
lines.extend(["","## 关系索引","","| 编号 | 起点 | 关系 | 终点 | 证据 |","|---|---|---|---|---|"])
for r in relations.values():
    lines.append(f"| {r['id']} | {link(r['from'])} | {r['predicate']} | {link(r['to'])} | {r['source']}，{r['locator']} |")
lines.extend(["","## 局部图谱","","![形制与印痕](process.png)","","![图像与指名](identity.png)","","## 核验与纠偏","","以下为AI对照材料的记录，学生人工抽检待补。",""])
for a in data["review"]:
    lines.append(f"- **{a['id']} {a['decision']}**　{a['candidate']}。{a['reason']}　学生意见　{a['student_review']}")
lines.extend(["","## 复算","","运行 `python build.py` 检查主键、证据编号、关系端点和重复关系，并重建阅读记录、知识卡和索引。R20 已撤销，见 A08。关系数量按实际条目计算。两张既有局部图的绘制程序见 `draw.py`。",""])
(base/"README.md").write_text("\n".join(lines),encoding='utf-8')
print("来源",len(sources),"知识元",len(units),"关系",len(relations),"判读",len(data['review']),dict(Counter(u['type'] for u in units.values())))
