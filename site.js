(function(){
  var b=document.querySelector('.bk-menu-ac'),n=document.getElementById('bk-nav');
  if(b&&n){b.addEventListener('click',function(){var a=n.classList.toggle('acik');b.setAttribute('aria-expanded',a?'true':'false');});}
})();
