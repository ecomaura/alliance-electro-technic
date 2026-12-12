(()=>{const WA="919999999999"; // EDIT: WhatsApp number with country code, digits only
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const link=t=>`https://wa.me/${WA}?text=${encodeURIComponent(t)}`;
$$("[data-wa]").forEach(a=>a.href=link(a.dataset.wa));
const hd=$("#hd"),nav=$("#nav"),b=$("#burger");
addEventListener("scroll",()=>hd.classList.toggle("sc",scrollY>10),{passive:true});
b.onclick=()=>{const o=nav.classList.toggle("open");b.setAttribute("aria-expanded",o)};
$$("#nav a").forEach(a=>a.onclick=()=>nav.classList.remove("open"));
$("#yr").textContent=new Date().getFullYear();
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}}),{threshold:.12});
$$(".rv").forEach(e=>io.observe(e));
const co=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;co.unobserve(e.target);const el=e.target,n=+el.dataset.n,s=el.dataset.s||"",t0=performance.now();
const f=t=>{const p=Math.min((t-t0)/1600,1);el.textContent=Math.round(n*(1-Math.pow(1-p,3)))+s;p<1&&requestAnimationFrame(f)};requestAnimationFrame(f)}));
$$("[data-n]").forEach(e=>co.observe(e));
const sl=$$(".slide"),dt=$$("#dots i");let i=0;
if(sl.length>1)setInterval(()=>{sl[i].classList.remove("on");dt[i].classList.remove("on");i=(i+1)%sl.length;sl[i].classList.add("on");dt[i].classList.add("on")},5000);
const f=$("#cf");if(f)f.onsubmit=e=>{e.preventDefault();const d=new FormData(f);
open(link(`Hello, I am ${d.get("name")} (${d.get("phone")}). Product: ${d.get("product")}. ${d.get("msg")}`),"_blank","noopener")};
})();
