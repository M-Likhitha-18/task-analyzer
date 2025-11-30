let tasksLocal=[];
let counter=1;

function uid(){return String(counter++)}

document.getElementById("task-form").addEventListener("submit", e=>{
  e.preventDefault();
  tasksLocal.push({
    id:uid(),
    title:document.getElementById("title").value,
    due_date:document.getElementById("due_date").value,
    estimated_hours:parseFloat(document.getElementById("estimated_hours").value)||1,
    importance:parseInt(document.getElementById("importance").value)||5,
    dependencies:document.getElementById("dependencies").value.split(',').map(s=>s.trim()).filter(Boolean)
  });
  alert("Added");
  e.target.reset();
});

document.getElementById("analyze").addEventListener("click", async ()=>{
  const bulk=document.getElementById("bulk").value.trim();
  let tasks=[...tasksLocal];
  if(bulk){
    try{ tasks = tasks.concat(JSON.parse(bulk)) }
    catch{ alert("Invalid JSON"); return }
  }
  if(!tasks.length){ alert("No tasks"); return }

  let strategy=document.getElementById("strategy").value;

  const res=await fetch("/api/tasks/analyze/?strategy="+strategy,{
    method:"POST",
    headers:{"Content-Type":"application/json"},
    body:JSON.stringify(tasks)
  });
  const data=await res.json();
  render(data);
});

function render(list){
  const r=document.getElementById("results");
  r.innerHTML="";
  list.forEach(t=>{
    let div=document.createElement("div");
    div.className="task";
    div.classList.add(
      t.score>=70?"priority-high":
      t.score>=40?"priority-medium":
      "priority-low"
    );
    div.innerHTML=`<b>${t.title}</b> (Score: ${t.score})<br>
    ${t.explanation}<br>
    Due: ${t.due_date||"-"} | Hours:${t.estimated_hours} | Importance:${t.importance}`;
    r.appendChild(div);
  });
}