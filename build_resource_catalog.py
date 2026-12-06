"""Expose tracked project history and assets without copying temporary downloads."""
import subprocess,json,html,collections
from pathlib import Path
root=Path(__file__).resolve().parent
paths=subprocess.check_output(['git','ls-tree','-r','--name-only','HEAD'],cwd=root,text=True,encoding='utf-8').splitlines()
groups=collections.defaultdict(list)
for p in paths:
 if p.startswith('.') or any(x in p for x in ('__pycache__','node_modules')):continue
 groups[p.split('/')[0] if '/' in p else '프로젝트 문서와 페이지'].append(p)
out=root/'resources';out.mkdir(exist_ok=True)
(out/'catalog.json').write_text(json.dumps(dict(source_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip(),files=paths),ensure_ascii=False,indent=2),encoding='utf-8')
body=''
for group,items in sorted(groups.items()):
 body+=f'<details><summary>{html.escape(group)} · {len(items)}개</summary><ul>'
 for p in items:body+=f'<li><a href="../{html.escape(p,quote=True)}">{html.escape(p)}</a></li>'
 body+='</ul></details>'
page='''<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>파우스트 · 작업 기록과 리소스</title><style>body{max-width:1000px;margin:40px auto;padding:20px;background:#f7f4e9;color:#263e30;font:16px/1.8 system-ui}a{color:inherit;overflow-wrap:anywhere}details{border:1px solid #d6dbca;border-radius:10px;padding:12px 18px;margin:14px 0}summary{cursor:pointer}li{margin:6px 0}</style><h1>작업 기록과 리소스</h1><p>원문과 각색문, 삽화·설정집, 문장별 음성, TTS 제작 도구와 검증 기록을 모았습니다. 아래 목록은 Git에 등록된 자료입니다. 계획·초안·검증 보고서는 작성 당시의 상태를 설명하며, 기능 완료 여부는 각 보고서의 검증 범위를 확인해 주세요.</p><nav><a href="../index.html">책 읽기</a> · <a href="../tts/">TTS 코드 복사</a> · <a href="../art-bible/index.html">설정집</a> · <a href="https://github.com/kingspledu/faust-reader/commits/main/">전체 변경 이력</a></nav>'''+body+'</html>'
(out/'index.html').write_text(page,encoding='utf-8')
index=root/'index.html';s=index.read_text(encoding='utf-8');link='<p style="text-align:center"><a href="resources/">작업 기록과 전체 리소스</a></p>'
if 'href="resources/"' not in s:s+=link;index.write_text(s,encoding='utf-8')
print('Cataloged',len(paths),'tracked files')
