const API_URL = (location.hostname === 'localhost' || location.hostname === '127.0.0.1')
  ? 'http://localhost:5000'
  : 'http://backend:5000';

async function loadTodos(){
  const res = await fetch(API_URL + '/todos');
  const todos = await res.json();
  const list = document.getElementById('list');
  list.innerHTML = '';
  todos.forEach(t => {
    const li = document.createElement('li');
    li.textContent = (t.done ? '✔ ' : '') + t.title;
    li.style.cursor = 'pointer';
    li.onclick = () => toggle(t.id, !t.done);
    list.appendChild(li);
  });
}

async function addTodo(){
  const input = document.getElementById('newTodo');
  const title = input.value.trim();
  if(!title) return alert('Enter a title');
  await fetch(API_URL + '/todos', {
    method: 'POST',
    headers: {'Content-Type':'application/json'},
    body: JSON.stringify({title})
  });
  input.value = '';
  loadTodos();
}

async function toggle(id, done){
  await fetch(API_URL + '/todos/' + id, {
    method: 'PUT',
    headers: {'Content-Type':'application/json'},
    body: JSON.stringify({done})
  });
  loadTodos();
}

document.getElementById('addBtn').onclick = addTodo;
loadTodos();
