import json
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "data/projects.json").read_text(encoding="utf-8"))
(ROOT / "assets/projects-data.js").write_text("window.PORTFOLIO_PROJECTS = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n", encoding="utf-8")
asset_version = hashlib.sha256((ROOT / "data/projects.json").read_bytes() + (ROOT / "assets/portfolio.js").read_bytes() + (ROOT / "assets/portfolio.css").read_bytes()).hexdigest()[:12]
for page_name in ["index.html", "project.html"]:
    page_path = ROOT / page_name
    page_html = page_path.read_text(encoding="utf-8")
    for asset_path in ["assets/portfolio.css", "assets/projects-data.js", "assets/portfolio.js"]:
        page_html = re.sub(re.escape(asset_path) + r'(?:\?v=[^"]*)?"', f'{asset_path}?v={asset_version}"', page_html)
    page_path.write_text(page_html, encoding="utf-8")
type_label = {"Development":"Development", "Research":"Research", "Proposal":"Proposal", "Idea":"Idea"}
awards = []
authorship = []
for p in data:
    if p.get("awards"): awards.extend(p["awards"])
    if p.get("authorship"): authorship.append(p)
    (ROOT / "projects" / p["slug"]).mkdir(parents=True, exist_ok=True)
    detail = [f"# {p['title']}", "", f"> {p['summary']}", "", f"**주요 역량**: {' · '.join(p['skills'])}", "",
              "| 항목 | 내용 |", "|---|---|",
              f"| 유형 | {p['type']} |", f"| 활동일 | {p.get('date') or '진행 중'} ({p.get('date_basis','')}) |",
              f"| 활동 | {p['activity'] or '기록된 프로젝트'} |", f"| 참여 | {p['participation']} |",
              f"| 역할 | {p['role']} |"]
    if p.get("awards"): detail.append(f"| 공모전·수상 | {' · '.join(p['awards'])} |")
    if p.get("authorship"): detail.append(f"| 논문 저자 | {p['authorship']} |")
    detail += ["", "## 최종 결과물", ""]
    ds = p.get("deliverables", [])
    if ds:
        detail += [f"- [{x['label']}]({x['path']})" for x in ds]
    else:
        detail.append("공개 가능한 최종 결과물은 확인되지 않음.")
    for i, (heading, body) in enumerate(zip([
        "프로젝트 배경 및 목적","주요 내용 및 기능","핵심 기술 및 적용 방법론",
        "프로세스 및 구현 구조","최종 결과 및 성과","구현 범위 및 한계","담당 역할 및 기여"
    ], p["sections"]), 1):
        detail += ["", f"## {i}. {heading}", "", body]
    for link in p.get("external_links", []):
        detail += ["", f"[{link['label']}]({link['url']})"]
    (ROOT / "projects" / p["slug"] / "README.md").write_text("\n".join(detail)+"\n", encoding="utf-8")

dated = sorted((p for p in data if p.get("date")), key=lambda x:x["date"], reverse=True)
ongoing = [p for p in data if not p.get("date")]
anchor_targets = {}
for typ in ["Development", "Research", "Proposal", "Idea"]:
    match = next((p for p in ongoing + dated if p["type"] == typ), None)
    if match: anchor_targets[match["slug"]] = typ.lower()
def row(p):
    date = p.get("date","진행 중")[5:].replace("-", ".") if p.get("date") else "진행 중"
    anchor = f'<a id="{anchor_targets[p["slug"]]}"></a> ' if p["slug"] in anchor_targets else ""
    colors = {"Development":"2563EB", "Research":"15803D", "Proposal":"7C3AED", "Idea":"B7791F"}
    badge = f"![{p['type']}](https://img.shields.io/badge/{p['type']}-{colors[p['type']]}?style=flat)"
    details = [p["summary"]]
    activity = " · ".join(x for x in [p.get("activity"), p.get("participation"), p.get("role")] if x)
    if activity: details.append(activity)
    signals = [*p.get("awards", [])]
    if p.get("authorship"): signals.append(p["authorship"])
    if signals: details.append("**" + " · ".join(signals) + "**")
    details.append(" · ".join(p.get("skills", [])))
    links = [f"[{x['label']}]({x['url']})" for x in p.get("external_links", [])]
    if links: details.append("링크: " + " · ".join(links))
    details.append(f"[상세 보기 ↗](projects/{p['slug']}/README.md)")
    title = p["title"].replace("|", "\\|").replace("\n", " ")
    details = [x.replace("|", "\\|").replace("\n", " ") for x in details]
    return f"| {anchor}{date}<br>{badge} | **[{title}](projects/{p['slug']}/README.md)**<br>{'<br>'.join(details)} |"
lines = ["# 구보민 포트폴리오", "", "AI · 데이터 분석 · 예측 · 생산관리 · 품질관리 · SCM", "",
         "데이터와 AI를 기반으로 산업의 문제를 분석하고, 실질적인 해결 방안을 탐구합니다.", "",
         "[웹 포트폴리오 및 유형별 필터 ↗](https://9box2.github.io/project-portfolio/)", "",
         "프로젝트는 대표 활동일 기준 최신순임. 참여 여부·제출·수상 등이 확인되지 않은 항목은 상세 페이지에 그 상태를 표시함.", "",
         "유형 필터: [Development](#development) · [Research](#research) · [Proposal](#proposal) · [Idea](#idea)", ""]
if ongoing:
    lines += ["## 진행 중", "", "| 날짜 | 프로젝트 정보 |", "|:---:|---|"]
    lines += [row(p) for p in ongoing]
    lines.append("")
for year in sorted({p["date"][:4] for p in dated}, reverse=True):
    lines += [f"## {year}", "", "| 날짜 | 프로젝트 정보 |", "|:---:|---|"]
    lines += [row(p) for p in dated if p["date"].startswith(year)]
    lines.append("")
(ROOT / "README.md").write_text("\n".join(lines), encoding="utf-8")

