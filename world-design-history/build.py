"""Python 3.9+. Run in the unpacked folder to rebuild the Markdown indexes and cards."""
from pathlib import Path
import json,collections
base=Path(__file__).resolve().parent
d=json.loads((base/'data.json').read_text(encoding='utf8'))
def keyed(kind,by='id'):
    a={n[by]:n for n in d[kind]}
    assert len(a)==len(d[kind]),kind
    return a
N=keyed('nodes');E=keyed('edges');C=keyed('cases');H=keyed('chapters','chapter');M=keyed('museums');A=keyed('reviews')
T={'culture':'文化','place':'地点','event':'事件','term':'术语','concept':'观念','person':'人物','work':'作品','procedure':'工序','publication':'出版物','institution':'机构','building':'建筑'}
assert set(H)==set(range(1,38))=={v['chapter'] for v in C.values()}
assert len({n['name'] for n in N.values()})==len(N)
def write(f,t):(base/f).write_text('\n'.join(t)+'\n',encoding='utf8')
def loc(c):return f"卷{c['source'][1]} 第{c['chapter']}章，纸本第{c['print_page']}页，分章 PDF 第{c['pdf_page']}页"
def link(k,folder='cards/'):return '['+k+' '+N[k]['name']+']('+folder+k+'.md)'
def tri(e,f='cards/'):return link(e['from'],f)+' → '+e['predicate']+' → '+link(e['to'],f)
rel=collections.defaultdict(list);refs=collections.defaultdict(list);assoc=collections.defaultdict(set);dupes=set()
for c in C.values():
    h=H[c['chapter']]
    assert c['source']=='V'+str(h['volume']) and c['print_page']>0 and 1<=c['pdf_page']<=h['pages'] and c['keyword'] and c['note']
for r in E.values():
    a,z=r['from'],r['to'];k=r['case'];u=(a,r['predicate'],z)
    assert u not in dupes and a!=z and a in N and z in N and k in C and u[1].strip(),r
    dupes.add(u)
    rel[k].append(r)
    for i,j in [(a,z),(z,a)]:refs[i].append(r);assoc[i].add(j)
assert set(C)==set(rel) and set(refs)==set(N)
chs=lambda i:sorted({C[e['case']]['chapter'] for e in refs[i]})
cross=sorted([k for k in N if len(chs(k))>1],key=lambda k:(-len(chs(k)),k))
left=set(N);sizes=[]
while left:
    found=set();stack=[min(left)]
    while stack:
        v=stack.pop()
        if v in found: continue
        found.add(v);stack.extend(assoc[v]-found)
    sizes.append(len(found));left-=found
pages=len({(c['chapter'],c['pdf_page']) for c in C.values()})
hz=lambda xs:'、'.join(str(x) for x in xs)
(base/'cards').mkdir(exist_ok=True)
for i,n in N.items():
    a=['# '+i+'　'+n['name'],'','主类型为'+T[n['type']]+'，细分为'+n['role']+'。','']
    if n['aliases']:a+=['其他检索写法包括'+hz(n['aliases'])+'。','']
    for k in dict.fromkeys(e['case'] for e in refs[i]):
        c=C[k];a+=['## '+k+'　'+c['title'],'',loc(c)+'。检索词为“'+c['keyword']+'”。','',c['note'],'']
        a+=['- '+r['id']+'　'+tri(r,'') for r in refs[i] if r['case']==k]+['']
    for m in M.values():
        if m['node']==i:a+=['['+m['museum']+' '+m['number']+']('+m['url']+')　'+m['note'],'']
    rs=[r for r in d["reading"] if set(r["cases"]) & {e["case"] for e in refs[i]}]
    if rs:
        a+=['## 相关案例的延伸阅读','','[专题文献及阅读范围](../readings.md)','']+['- '+r['id']+'　['+r['short']+']('+r['url']+')　'+r['access'] for r in rs]+['']
    a+=['[回到主目录](../README.md)　[全部章例](../cases.md)　[关系表](../relations.md)']
    write('cards/'+i+'.md',a)
cs=['# 两卷案例与出处','','[主目录](README.md)　[全部关系](relations.md)','','页码以本次教师分章文件为准。正文中的印刷页码和单个 PDF 文件页码分别记录。']
for k,c in C.items():
    cs+=['','## '+k+'　'+c['title'],'',loc(c)+'。原文件为《'+H[c['chapter']]['filename']+'》。','','检索“'+c['keyword']+'”。'+c['note'],'']
    cs+=['- '+e['id']+'　'+tri(e) for e in rel[k]]
write('cases.md',cs)
write('relations.md',['# 教材内部关系','','[主目录](README.md)　[按原页查阅](cases.md)','','|编号|起点|关系|终点|出处|','|---|---|---|---|---|']+[f"|{i}|{link(e['from'])}|{e['predicate']}|{link(e['to'])}|{e['case']}　{loc(C[e['case']])}|" for i,e in E.items()])
write('nodes.md',['# 知识卡目录','','[主目录](README.md)','','|知识元|主类型|细分|章号|','|---|---|---|---|']+[f"|{link(i)}|{T[n['type']]}|{n['role']}|{hz(chs(i))}|" for i,n in N.items()])
intro=['# '+d['title'],'','《设计史论》任务一，图谱版。教材覆盖史前至二战结束，按问题选取案例。每章至少选一处。同一页可以有多个案例。','','[交互图谱](graph.html)　[建设报告](report.pdf)　[专题文献](readings.md)　[按章节查案例](cases.md)　[知识卡目录](nodes.md)　[有向关系表](relations.md)　[原文核对与修订记录](review.md)　[核对资料 PDF](review.pdf)　[数据](data.json)','','## 纳入范围','',d['book']+'。教材按一种两卷计。另有8项专题材料选读、2篇仅查摘要的论文线索及7条馆藏著录。外部来源单列，书内关系可逐条追到教材。原书和论文全文未随库分发。', '',f"全书 {len(H)} 章共选 {len(C)} 条案例记录，定位到 {pages} 个不同的分章文件页。主库有 {len(N)} 个知识元、{len(E)} 条有向关系，{len(cross)} 个知识元在两章及以上出现。前期圆柱印章子库单独保存，此处只统计全书主库。",'','## 跨章问题']
for q in d['topics']:
    assert all(y in assoc[x] for x,y in zip(q['path'],q['path'][1:]))
    intro+=['','### '+q['question'],'',q['answer'],'','依次查阅　'+'　/　'.join(link(i) for i in q['path'])]
intro+=['','## 跨章出现的知识元','','从任一张卡可以查到每条关系的方向及其原页。以下章号只作导航，不计入关系。','']+['- '+link(i)+'　见第'+hz(chs(i))+'章。' for i in cross]
intro+=['','## 馆藏对读','','M1至M4于2026年12月7日查阅，M5至M7于12月8日查阅。下列资料不增加主库关系数。','']+['- '+k+'　['+m['museum']+' '+m['number']+']('+m['url']+')　'+link(m['node'])+'。'+m['note'] for k,m in M.items()]
intro+=['','## 怎样复算','','在本目录运行 python build.py。脚本校验唯一编号、关系方向、端点、证据定位、重复三元组、跨章路径和章节覆盖，随后生成卡片和文字索引。报告与本地阅读页是本次导出的固定版本。','',f'忽略方向后有 {len(sizes)} 组连通的节点，最大一组 {max(sizes)} 个。没有孤立卡。部分案例只有章内关系，保留这些独立分组可以避免把同章出现或年代相近误写为影响。','', '每张卡用一个主类型。材料、构件、形式和器类按照术语细分。著录来源、章节、阅读问题、图号和核验记录单列。每条关系均出自教材中的叙述、图注或可定位的分类，需区分作者的解释、具体作品事实及本库的分类。']
intro[5:5]=['','## 查看交互图谱','','在仓库首页下载 world-design-history.zip，完整解压后，用浏览器打开 graph.html。GitHub 的文件预览页只显示源代码。图谱、阅读页与报告可离线查阅，外部馆藏和专题文献需联网。','','圆点表示知识元。大小随全书直接关系数变化，颜色按11类区分。点击圆点查出处，点连线读方向和关系词。全书图按关联排布，距离不代表时代或影响强度。专题选读的三张图从原表选取关系，依次展示家具框架、产品系列与青花瓷。图中只保留讨论需要的部分关系。','','当前图谱和报告是固定导出版本。更改书目或关系后还需重新导出配套图和报告。']
intro[5:5]=['','## 个人抽检','','12 项文献对照中，选取圆柱印章（A06）、红蓝椅（A08）和青花瓷（A11）核查。三项均选择“保留”。具体表述与原页位置见[核对记录](review.md)。']
write('README.md',intro)
print('Cases, source pages, nodes, edges, cross-chapter nodes, components, largest group:',len(C),pages,len(N),len(E),len(cross),len(sizes),max(sizes))


L=keyed('reading')
assert len({r['url'] for r in L.values()})==len(L)
for a in A.values():assert a['sources'] and set(a['sources'])<=set(C)|set(M)|set(L)
for m in M.values():assert m['node'] in N
t=['# 专题文献与选读记录','','[目录](README.md)　[教材案例](cases.md)','','查阅于2026年12月8日。前八项选读正文或展览资料，最后两项仅查摘要。以下为对读笔记，引用范围以每条所列位置为准。']
for i,r in L.items():
    assert set(r['cases'])<=set(C) and r['cases'] and r['locator'] and r['url'].startswith('https://')
    t+=['','## '+i+'　'+r['short']+'　／　'+r['access'],'',r['citation'],'','['+r['kind']+'原始页面]('+r['url']+')　'+r['locator'],'',r['note'],'']
    for j in r['cases']:
        t+=['- '+j+'　'+C[j]['title']+'。'+loc(C[j])+'。查阅 '+link(rel[j][0]['from'])+'。']
write('readings.md',t)
print('External readings linked to',len({i for r in L.values() for i in r['cases']}),'different textbook cases.')

mt=['# 原文核对与修订记录','','[主目录](README.md)　[阅读版](review.pdf)　[案例与页码](cases.md)','','本次围绕12个容易误判的问题，对照13章中的25条案例，涉及24个不同的教材文件页。本人抽检仅涉及 A06、A08、A11，三项均勾选“保留”。文献对照说明与个人选择分开记录。方法与分工见[交互图谱](graph.html)　[建设报告](report.pdf)第二节。']
for k,r in A.items():
    assert all(r[x] for x in ['answer','action','sources','targets'])
    mt+=['','## '+k+'　'+r['question'],'',r['answer'],'','**入库处理**　'+r['action'],'']
    if r.get('spot_check'):
        assert r['spot_check']['decision']==r['human']
        mt+=['**本人抽检**　'+r['human'],'','抽检表述　'+r['spot_check']['statement'],'']
    for t in r['targets']:
        if t in E:
            assert E[t]['case'] in r['sources']
            mt+=['- '+t+'　'+tri(E[t])]
        else:mt+=['- '+link(t)]
    mt+=['','**出处**','']
    for i in r['sources']:
        if i in C:mt+=['- '+i+'　'+loc(C[i])+'，查找“'+C[i]['keyword']+'”。']
        elif i in M:mt+=['- '+i+'　['+M[i]['museum']+' '+M[i]['number']+']('+M[i]['url']+')']
        else:mt+=['- '+i+'　['+L[i]['short']+']('+L[i]['url']+')　'+L[i]['locator']]
assert [k for k,r in A.items() if r.get('spot_check')]==d['review_scope']['spot_checks']
write('review.md',mt)

g=base/'graph.html'
if g.exists():
    raw=g.read_text(encoding='utf8')
    data=json.loads(raw.split('id="db" type="application/json">')[1].split('</script>')[0])
    pos=json.loads(raw.split('id="geo" type="application/json">')[1].split('</script>')[0])
    assert data['d']==d and not data['files'],'Graph and data.json do not match'
    assert set(pos['0'])==set(N)
    for j in H:
        assert set(pos[str(j)])=={e[m] for e in E.values() if C[e['case']]['chapter']==j for m in ('from','to')}
    print('Graph snapshot matches full book and all 37 chapter views.')
