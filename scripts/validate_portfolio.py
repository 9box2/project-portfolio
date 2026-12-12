import json, re, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
data=json.loads((root/"data/projects.json").read_text(encoding="utf-8"))
runtime=(root/"assets/projects-data.js").read_text(encoding="utf-8") if (root/"assets/projects-data.js").exists() else ""
prefix="window.PORTFOLIO_PROJECTS = "
if not runtime.startswith(prefix) or not runtime.rstrip().endswith(";"): errors.append("generated runtime data file missing or malformed")
else:
    try:
        runtime_data=json.loads(runtime[len(prefix):].rstrip()[:-1])
        if len(runtime_data)!=len(data): errors.append("runtime data project count differs from source")
    except Exception as exc: errors.append("runtime data is invalid JSON: "+str(exc))
errors=[]
if len(data)!=18: errors.append(f"expected 18 projects, got {len(data)}")
if sum(len(p.get("awards",[])) for p in data)!=4: errors.append("expected 4 distinct award records")
if sum(bool(p.get("authorship")) for p in data)!=3: errors.append("expected 3 authored research entries")
excluded=["대한전기학회 대학생 작품경진대회 입찰전략 연구","재맞고 우수사례","P-프로젝트","생성형 AI 활용사례","ENSAPIA"]
all_text="\n".join([json.dumps(data,ensure_ascii=False), (root/"README.md").read_text(encoding="utf-8")])
readme=(root/"README.md").read_text(encoding="utf-8")
if "| 날짜 | 프로젝트 정보 |" in readme: errors.append("README should use a single-column project timeline")
if readme.count("### [")!=18: errors.append("README should contain 18 linked project headings")
for typ,color in {"Development":"2563EB", "Research":"15803D", "Proposal":"7C3AED", "Idea":"B7791F"}.items():
    if f"badge/{typ}-{color}?style=flat" not in (root/"README.md").read_text(encoding="utf-8"): errors.append("missing GitHub README type badge: "+typ)
for item in excluded:
    if item in all_text: errors.append("excluded project exposed: "+item)
for p in data:
    readme=root/"projects"/p["slug"]/"README.md"
    if not readme.exists(): errors.append("missing detail: "+p["slug"]); continue
    t=readme.read_text(encoding="utf-8")
    for h in ["프로젝트 배경 및 목적","주요 내용 및 기능","핵심 기술 및 적용 방법론","프로세스 및 구현 구조","최종 결과 및 성과","구현 범위 및 한계","담당 역할 및 기여"]:
        if h not in t: errors.append(f"{p['slug']}: missing section {h}")
    for d in p.get("deliverables",[]):
        if not (root/"projects"/p["slug"]/d["path"]).exists(): errors.append(f"{p['slug']}: broken deliverable {d['path']}")
    if any(x["url"].startswith("https://www.notion.so") for x in p.get("external_links",[])): errors.append(f"{p['slug']}: private Notion link")
private=re.compile(r"\b\d{3}-\d{3,4}-\d{4}\b|[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}",re.I)
for f in [root/"README.md",root/"data/projects.json",*(root/"projects"/p["slug"]/"README.md" for p in data)]:
    if f.exists() and private.search(f.read_text(encoding="utf-8")): errors.append("possible personal contact data: "+str(f.relative_to(root)))
if errors: print("\n".join(errors)); sys.exit(1)
print("PASS: 18 projects, 4 awards, 3 authorship records, exclusions absent, detail sections and deliverable paths valid, no detected email/phone.")

