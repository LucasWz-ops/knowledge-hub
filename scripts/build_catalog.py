"""Generate public index and resource pages from the approved catalog. No third-party dependencies."""
from pathlib import Path
import json,re,sys
ROOT=Path(__file__).resolve().parents[1]
DOCS=ROOT/'docs'
items=json.loads((ROOT/'content/catalog.json').read_text(encoding='utf-8'))
cats=json.loads((ROOT/'content/categories.json').read_text(encoding='utf-8'))
ids=set(); expected=set()
for x in items:
    assert x['release']=='public', 'Only public-approved content is allowed in this repository'
    assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',x['id']) and x['id'] not in ids
    ids.add(x['id']); assert x['category'] in cats
    rel=Path(x['file']); assert not rel.is_absolute() and '..' not in rel.parts and rel.parts[0]=='assets'
    p=DOCS/rel; assert p.is_file() and p.resolve().is_relative_to((DOCS/'assets').resolve())
    expected.add(p.resolve())
    for key in ['title','summary','kind','version']: assert isinstance(x[key],str) and x[key].strip()
assert {p.resolve() for p in (DOCS/'assets').rglob('*') if p.is_file()}==expected, 'Unregistered asset found: remove it or register approved public content'
res=DOCS/'resources';res.mkdir(exist_ok=True)
for p in res.glob('*.md'):
    if p.stem not in ids: p.unlink()
lines=['# Lucas Knowledge Hub','','统一访问公开知识成果与本人授权的私有资产。','',f'**{len(items)} 份资源 · {len(cats)} 个分类**','','> 公开目录只展示已获公开授权的资料。私有视觉图库通过个人账号进入，原件不会进入公开站点。','','使用顶部搜索框查找资源名称、摘要或 Markdown 页面正文。','','**[进入私有资产库](private.html)** · [进入公开视觉资产库](visual.md)','']
for cat in cats:
    group=[x for x in items if x['category']==cat]
    lines += [f'## {cat}（{len(group)}）','']
    if not group: lines += ['暂无已发布资源。',''];continue
    for x in group:
        lines += [f"- **[{x['title']}](resources/{x['id']}.md)** — V{x['version']} · {x['kind']}：{x['summary']}"]
    lines+=['']
(DOCS/'index.md').write_text('\n'.join(lines),encoding='utf-8')
for x in items:
    asset=DOCS/x['file']; url='../'+x['file']; demo='示例资料' if x.get('demo') else '公开资料'
    out=[f"# {x['title']}",'',f"**{x['category']} · {x['kind']} · V{x['version']} · {demo}**",'',x['summary'],'',f'[下载原文件]({url}){{: download="{x["id"] + (".md" if asset.name.endswith(".md.txt") else asset.suffix)}" }}','']
    if asset.suffix.lower() in {'.png','.jpg','.jpeg','.webp','.gif'}: out += [f'![作品预览]({url})', '']
    if asset.suffix=='.html': out += [f'[在线打开]({url})', '']
    if asset.name.endswith('.md.txt'): out += ['## 正文','',asset.read_text(encoding='utf-8')]
    elif asset.suffix=='.csv': out += ['## 内容预览','','\x60\x60\x60csv',asset.read_text(encoding='utf-8').strip(),'\x60\x60\x60']
    (res/(x['id']+'.md')).write_text('\n'.join(out)+'\n',encoding='utf-8')
print(f'PASS: {len(items)} public resources, {len(cats)} categories, asset allowlist validated')

# Public gallery is derived ONLY from the already-validated public catalog.
visuals=[x for x in items if Path(x['file']).suffix.lower() in {'.png','.jpg','.jpeg','.webp','.gif'}]
gallery=['# 公开视觉资产库','','仅展示已获公开授权的视觉作品。点击作品可阅读详情及下载原件。','',f'**{len(visuals)} 项公开视觉资产**','','[进入私有资产库](private.html) · [返回知识库首页](index.md)','']
if not visuals: gallery += ['暂无已公开的视觉作品。已私有归档的图片请从上方私有资产库进入。','']
for cat in cats:
    group=[x for x in visuals if x['category']==cat]
    if not group: continue
    gallery += [f'## {cat}','']
    for x in group:
        gallery += [f"### {x['title']}",'',f"![作品预览]({x['file']}){{: loading=lazy width=320 }}",'',f"V{x['version']} · {x['kind']}",'',f"[查看详情](resources/{x['id']}.md) · [下载原图]({x['file']}){{: download }}",'']
(DOCS/'visual.md').write_text('\n'.join(gallery)+'\n',encoding='utf-8')
print(f'PASS: {len(visuals)} authorized public visual assets')
