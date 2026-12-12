(function(){
var K='ascend_view',v=null;
try{v=localStorage.getItem(K)}catch(e){}
var b=document.createElement('button');b.id='vt';document.body.appendChild(b);
function set(x){
 document.body.classList.toggle('laptop',x==='laptop');
 document.body.classList.toggle('portrait',x!=='laptop');
 b.textContent=x==='laptop'?'📱 Portrait mode':'🖥 Laptop mode';
 try{localStorage.setItem(K,x)}catch(e){}
}
set(v||(innerWidth>=900?'laptop':'portrait'));
b.onclick=function(){set(document.body.classList.contains('laptop')?'portrait':'laptop')};
addEventListener('resize',function(){if(innerWidth<900&&document.body.classList.contains('laptop'))set('portrait')});
})();
