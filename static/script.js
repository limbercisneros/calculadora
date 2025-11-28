function add(n){ 
  const d = document.getElementById('display');
  d.value = (d.value === "0" ? n : d.value + n);
}
function clearDisplay(){
  document.getElementById('display').value = "";
}
async function calcular(){
  const exp = document.getElementById('display').value || "";
  const fd = new FormData();
  fd.append('expresion', exp);

  const res = await fetch('/operar', { method: 'POST', body: fd });
  const txt = await res.text();
  document.getElementById('display').value = txt;
}

// allow keyboard
document.addEventListener('keydown', (e)=>{
  const allowed = "0123456789+-*/().";
  if(allowed.includes(e.key)){
    add(e.key);
  } else if(e.key === 'Enter'){
    calcular();
  } else if(e.key === 'Backspace'){
    const d = document.getElementById('display');
    d.value = d.value.slice(0,-1);
  } else if(e.key === 'c' && (e.ctrlKey || e.metaKey)){
    clearDisplay();
  }
});
function borrarUltimo() {
    let input = document.getElementById("display");
    input.value = input.value.slice(0, -1);
}