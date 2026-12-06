const menu=document.getElementById("menu");
const nav=document.getElementById("navlinks");
menu.addEventListener("click",()=>{nav.classList.toggle("open");menu.textContent=nav.classList.contains("open")?"×":"☰";});
nav.querySelectorAll("a").forEach(a=>a.addEventListener("click",()=>{nav.classList.remove("open");menu.textContent="☰";}));
const toast=document.getElementById("toast");let timer;
document.querySelectorAll("[data-copy]").forEach(button=>button.addEventListener("click",async()=>{
  const value=button.dataset.copy.replaceAll("&quot;",'"');
  try{await navigator.clipboard.writeText(value);toast.textContent="Copied to clipboard";}
  catch(error){toast.textContent="Clipboard unavailable in this browser";}
  toast.classList.add("show");clearTimeout(timer);timer=setTimeout(()=>toast.classList.remove("show"),2200);
}));
