const sectionNames=["프로젝트 배경 및 목적","주요 내용 및 기능","핵심 기술 및 적용 방법론","프로세스 및 구현 구조","최종 결과 및 성과","구현 범위 및 한계","담당 역할 및 기여"];
const esc=value=>String(value??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const projectUrl=id=>"project.html?id="+encodeURIComponent(id);
const prettyDate=date=>date?date.slice(5).replace("-","."):"진행 중";
async function loadProjects(){if(!Array.isArray(window.PORTFOLIO_PROJECTS))throw new Error("프로젝트 데이터를 불러오지 못함.");return window.PORTFOLIO_PROJECTS;}
function resultMarkup(project){
 const entries=[...(project.deliverables||[]).map(x=>({label:x.name,url:x.path,local:true})),...(project.external_links||[]).map(x=>({label:x.label,url:x.url,local:false}))];
 if(!entries.length)return "<span>공개 결과물 링크 확인 중</span>";
 return entries.map(x=>x.local?'<a href="'+esc(x.url)+'">'+esc(x.label)+'</a>':'<a href="'+esc(x.url)+'" target="_blank" rel="noopener noreferrer">'+esc(x.label)+'</a>').join('<span aria-hidden="true"> · </span>');
}
function projectRow(project){
 const meta=[project.activity,project.participation,project.role].filter(Boolean).map(esc);
 const signals=[...(project.awards||[]),project.authorship].filter(Boolean).map(esc);
 const awardMark=(project.awards||[]).length?'<span class="award-mark" aria-label="수상">🏆</span> ':"";
 return '<article class="project-row"><div class="project-date"><span>'+esc(prettyDate(project.date))+'</span><span class="type-badge" data-type="'+esc(project.type)+'">'+esc(project.type)+'</span></div><div class="project-content"><div class="project-title-line"><h3><a href="'+esc(projectUrl(project.id))+'">'+esc(project.title)+'</a></h3></div><p class="project-summary">'+esc(project.summary)+'</p><div class="project-meta">'+meta.map(x=>'<span>'+x+'</span>').join('<span aria-hidden="true"> · </span>')+'</div>'+(signals.length?'<div class="project-signals">'+awardMark+signals.join(" · ")+'</div>':"")+'<p class="project-skills">'+esc((project.skills||[]).join(" · "))+'</p><div class="project-meta">'+resultMarkup(project)+'</div></div></article>';
}
function setActiveFilter(value){document.querySelectorAll(".filter-button").forEach(button=>{const active=button.dataset.filter===value;button.classList.toggle("is-active",active);button.setAttribute("aria-pressed",String(active));});}
function renderTimeline(projects,filter="all"){
 const target=document.getElementById("timeline"),visible=projects.filter(p=>filter==="all"||p.type===filter);
 document.getElementById("result-count").textContent=visible.length+"개 프로젝트";
 if(!visible.length){target.innerHTML='<p class="empty-state">선택한 유형의 프로젝트가 없음.</p>';return;}
 const ongoing=visible.filter(p=>!p.date),dated=visible.filter(p=>p.date),years=[...new Set(dated.map(p=>p.date.slice(0,4)))].sort((a,b)=>b.localeCompare(a));let html="";
 if(ongoing.length)html+='<section aria-labelledby="ongoing-heading"><h2 class="ongoing-heading" id="ongoing-heading">진행 중</h2>'+ongoing.map(projectRow).join("")+"</section>";
 for(const year of years){const items=dated.filter(p=>p.date.startsWith(year));html+='<section aria-labelledby="year-'+year+'"><h2 class="year-heading" id="year-'+year+'">'+year+"</h2>"+items.map(projectRow).join("")+"</section>";}
 target.innerHTML=html;
}
function renderDetail(project){
 const target=document.getElementById("portfolio-detail");if(!project){target.innerHTML='<p class="empty-state">프로젝트를 찾을 수 없음.</p>';return;}
 document.title=project.title+" | 구보민 포트폴리오";
 const meta=[["대표 활동일",project.date?project.date.replaceAll("-","."):"진행 중"],["날짜 기준",project.date_basis],["활동",project.activity],["주최기관",project.organization],["참여 형태",project.participation],["담당 역할",project.role],["진행 상태",project.status],["저자 순서",project.authorship]].filter(row=>row[1]);
 const results=[...(project.deliverables||[]).map(x=>'<li><a href="'+esc(x.path)+'">'+esc(x.name)+"</a></li>"),...(project.external_links||[]).map(x=>'<li><a href="'+esc(x.url)+'" target="_blank" rel="noopener noreferrer">'+esc(x.label)+"</a></li>")];
 const awards=(project.awards||[]).length?'<p class="awards">수상 및 주요 성과: '+esc(project.awards.join(" · "))+"</p>":"";
 const resultList=results.length?"<ul>"+results.join("")+"</ul>":'<p class="no-results">확인된 공개 결과물 링크가 없음.</p>';
 target.innerHTML='<header class="detail-header"><span class="type-badge" data-type="'+esc(project.type)+'">'+esc(project.type)+'</span><h1>'+esc(project.title)+'</h1><p class="detail-summary">'+esc(project.summary)+'</p><p class="detail-skills"><strong>주요 역량:</strong> '+esc((project.skills||[]).join(" · "))+'</p><dl class="detail-meta">'+meta.map(row=>"<dt>"+esc(row[0])+"</dt><dd>"+esc(row[1])+"</dd>").join("")+"</dl>"+awards+'</header><section class="results"><h2>최종 결과물</h2>'+resultList+"</section>"+(project.sections||[]).map((body,index)=>'<section class="detail-section"><h2>'+(index+1)+". "+sectionNames[index]+"</h2><p>"+esc(body)+"</p></section>").join("");
}
(async function initPortfolio(){try{const projects=await loadProjects(),detail=document.getElementById("portfolio-detail");if(detail){const id=new URLSearchParams(location.search).get("id");renderDetail(projects.find(p=>p.id===id));return;}let filter="all";renderTimeline(projects,filter);document.querySelectorAll(".filter-button").forEach(button=>button.addEventListener("click",()=>{filter=button.dataset.filter;setActiveFilter(filter);renderTimeline(projects,filter);}));}catch(error){const target=document.getElementById("timeline")||document.getElementById("portfolio-detail");if(target)target.innerHTML='<p class="empty-state">'+esc(error.message)+"</p>";}})();

