 const navbarToggle = document.querySelector('.navbar-toggle')
 const navbarMenu = document.querySelector('.navbar-menu')

 navbarToggle.addEventListener('click',function(e){
    navbarToggle.classList.toggle('active');
    navbarMenu.classList.toggle('active');
    e.stopPropagation();
 })

 document.addEventListener('click' , ()=>{
    navbarToggle.classList.remove('active');
    navbarMenu.classList.remove('active');
    console.log('hello')
 })