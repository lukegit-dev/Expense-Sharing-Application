const byId = id => document.getElementById(id);

let context, budgets = [], selected = null;

const money = value => Number(value).toLocaleString('en-GB', {style:'currency', currency:'GBP'});

const message = text => { byId('message').textContent = text; };

async function api(operation, data) {
    const response = await fetch('/backend/budgets/' + operation, typeof data === 'object' ? {
        method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(data)
    } : {cache:'no-store'});
    if (response.status === 401) { location.href='/web/init/login.html'; throw Error('Session expired'); }
    const result = await response.json();
    if (!response.ok) throw Error(result.message || 'Request failed');
    return result;

}

function cell(row, text) { 
    const td=row.insertCell(); td.textContent=text; return td; 
}

function button(parent, text, action) { 
    const b=document.createElement('button'); 
    b.type='button'; 
    b.textContent=text; 
    b.addEventListener('click', action); 
    parent.appendChild(b); 
    return b; 
}
function render() {
    const year=byId('yearFilter').value, search=byId('search').value.toLowerCase();
    byId('rows').replaceChildren();
    for (const b of budgets) {
        const department=b.Department_Name || b.Department || 'All departments';
        if (year && String(b.Year)!==year || !(b.Name+' '+department).toLowerCase().includes(search)) continue;
        const row=byId('rows').insertRow();
        cell(row,b.Name); cell(row,department); cell(row,b.Year); cell(row,money(b.Amount)); cell(row,b.Status);
        button(cell(row,''),'Open',()=>openBudget(b.ID));
    }
    if (!byId('rows').rows.length) { const td=cell(byId('rows').insertRow(),'No matching budgets'); td.colSpan=byId('head').children.length; }
}
async function openBudget(id) {
    try {
        selected=(await api('get?budget_id='+encodeURIComponent(id))).budget;
        const b=selected;
        byId('details').hidden=false;
        byId('detailText').textContent=b.Name+' | '+money(b.Amount)+' | '+(b.Description || 'No description');
        // detail actions
    } catch(e) { message(e.message); }
}
async function load() {
    try {
        context=await api('context'); budgets=(await api('list')).budgets;
        const year=byId('yearFilter').value;
        byId('yearFilter').replaceChildren(new Option('All years',''));
        for (const y of [...new Set(budgets.map(b=>b.Year))].sort((a,b)=>b-a)) byId('yearFilter').add(new Option(y,y));
        byId('yearFilter').value=year;
        // initialise controls
        render();
    } catch(e) { message(e.message); }
}
byId('yearFilter').addEventListener('change',render);
byId('search').addEventListener('input',render);
// event handlers
load();
