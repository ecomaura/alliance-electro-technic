import re
V="1.2.0"
WA=re.search(r'<path d="([^"]+)"',open('/tmp/wa.svg').read()).group(1)
def sym(i,p): return f'<symbol id="i-{i}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{p}</symbol>'
SPR='<svg width="0" height="0" style="position:absolute" aria-hidden="true">'+''.join([
sym('shield','<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>'),
sym('bolt','<path d="M13 2L5 14h6l-1 8 8-12h-6z"/>'),
sym('gear','<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M19.1 4.9L17 7M7 17l-2.1 2.1"/>'),
sym('user','<circle cx="10" cy="8" r="4"/><path d="M3 21c0-4 3-6 7-6s7 2 7 6"/>'),
sym('arrow','<path d="M5 12h14M13 6l6 6-6 6"/>'),
sym('check','<path d="M5 12.5l4.5 4.5L19 7"/>'),
sym('phone','<path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/>'),
sym('mail','<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>'),
sym('pin','<path d="M12 21s7-6 7-11a7 7 0 10-14 0c0 5 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>'),
sym('factory','<path d="M3 21V10l6 4v-4l6 4V6h6v15z"/>'),
sym('cube','<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M4 7.5l8 4.5 8-4.5M12 12v9"/>'),
sym('cpu','<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>'),
sym('grid','<rect x="4" y="4" width="7" height="7"/><rect x="13" y="4" width="7" height="7"/><rect x="4" y="13" width="7" height="7"/><rect x="13" y="13" width="7" height="7"/>'),
sym('award','<circle cx="12" cy="9" r="5"/><path d="M8.5 13.5L7 21l5-3 5 3-1.5-7.5"/>'),
sym('menu','<path d="M4 7h16M4 12h16M4 17h16"/>'),
sym('close','<path d="M6 6l12 12M18 6L6 18"/>'),
sym('img','<rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="2"/><path d="M21 17l-5-5-9 8"/>'),
f'<symbol id="i-wa" viewBox="0 0 24 24" fill="currentColor"><path d="{WA}"/></symbol>']) +'</svg>'
def ic(n,c=''): return f'<svg class="i {c}"><use href="#i-{n}"/></svg>'
NAV=[('index','Home'),('about','About Us'),('products','Products'),('industries','Industries'),('quality','Quality'),('careers','Careers'),('contact','Contact')]
LOGO=f'assets/logo.svg?v={V}'
def page(slug,title,body,hero=None):
    nav=''.join(f'<a href="{s}.html"{" class=active" if s==slug else ""}>{t}</a>' for s,t in NAV)
    foot=''.join(f'<a href="{s}.html">{t}</a>' for s,t in NAV)
    h=''
    if hero: h=f'<section class="phero"><div class="wrap"><p class="eyebrow light">{hero[0]}</p><h1>{title}</h1><p>{hero[1]}</p></div></section>'
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>{title} | Alliance Electro Technic Pvt. Ltd.</title><meta name="description" content="Alliance Electro Technic - reliable LV/MV switchgear, panel boards and automation panels."><meta name="theme-color" content="#0b2447"><link rel="icon" href="{LOGO}"><link rel="stylesheet" href="assets/style.css?v={V}"></head><body>{SPR}
<header class="hd" id="hd"><div class="wrap hd-in"><a class="logo" href="index.html"><img src="{LOGO}" alt="Alliance Electro Technic" width="190" height="48"></a><nav id="nav" class="nav">{nav}<a class="btn sm navcta" href="contact.html">Get a Quote {ic('arrow')}</a></nav><button class="burger" id="burger" aria-label="Menu" aria-expanded="false">{ic('menu')}</button></div></header>
<main>{h}{body}</main>
<footer class="ft"><div class="wrap fgrid"><div><img src="{LOGO}" alt="Alliance Electro Technic" width="170" height="43" class="flogo"><p>Manufacturing high-performance, dependable and customised electrical switchgear for industrial, commercial and utility applications.</p></div><div><h4>Quick Links</h4>{foot}</div><div><h4>Contact</h4><p>{ic('pin','s')} Your Address, City, State, India</p><p>{ic('phone','s')} <a href="tel:+919999999999">+91 99999 99999</a></p><p>{ic('mail','s')} <a href="mailto:info@example.com">info@example.com</a></p></div></div><div class="wrap copy">&copy; <span id="yr">2026</span> Alliance Electro Technic Pvt. Ltd. All rights reserved.</div></footer>
<a class="wafab" data-wa="Hello, I would like to enquire about your switchgear products." href="#" target="_blank" rel="noopener" aria-label="Chat on WhatsApp"><svg class="i"><use href="#i-wa"/></svg></a>
<script src="assets/main.js?v={V}" defer></script></body></html>'''
IMAGE_MAP={
 'Factory image':('https://images.pexels.com/photos/10871585/pexels-photo-10871585.jpeg?auto=compress&dpr=1&h=750&w=1260','Two electricians working on industrial control panels'),
 'Manufacturing facility':('https://images.pexels.com/photos/33706880/pexels-photo-33706880/free-photo-of-industrial-electrical-control-room-interior.jpeg?auto=compress&dpr=1&h=750&w=1260','Industrial electrical panel manufacturing facility'),
 'Testing lab image':('https://images.pexels.com/photos/34526423/pexels-photo-34526423/free-photo-of-female-technician-working-on-electrical-control-panel.jpeg?auto=compress&dpr=1&h=750&w=1260','Technician inspecting an electrical control panel')
}
def ph(label='Image placeholder',c='',img=None,alt=None):
    item=IMAGE_MAP.get(label)
    if img or item:
        url=img or item[0]
        text=alt or (item[1] if item else label)
        return f'<div class="ph {c} photo"><img src="{url}" alt="{text}" loading="lazy" decoding="async"></div>'
    return f'<div class="ph {c}">{ic("img")}<span>{label}</span></div>'
def head(e,t,l=''): return f'<div class="sh rv"><p class="eyebrow">{e}</p><h2>{t}</h2>{l}</div>'
def cards(items,cls=''):
    return '<div class="grid '+cls+'">'+''.join(f'<div class="card rv" style="--d:{i*70}ms"><span class="ico">{ic(i_)}</span><h3>{t}</h3><p>{d}</p></div>' for i,(i_,t,d) in enumerate(items))+'</div>'
PROD=[('LV Switchgear','Power distribution and control up to 415V'),('MV Switchgear','Medium voltage solutions for critical applications'),('Panel Boards','Control, protection and monitoring panels'),('Automation Panels','PLC, SCADA and industrial automation panels')]
PRODUCT_IMAGES=[
 ('https://images.pexels.com/photos/33706880/pexels-photo-33706880/free-photo-of-industrial-electrical-control-room-interior.jpeg?auto=compress&dpr=1&h=750&w=1260','Industrial low-voltage switchgear cabinets'),
 ('https://images.pexels.com/photos/38217230/pexels-photo-38217230/free-photo-of-industrial-control-room-with-electrical-panels.jpeg?auto=compress&dpr=1&h=750&w=1260','Industrial medium-voltage electrical switchgear room'),
 ('https://images.pexels.com/photos/34526423/pexels-photo-34526423/free-photo-of-female-technician-working-on-electrical-control-panel.jpeg?auto=compress&dpr=1&h=750&w=1260','Technician inspecting an electrical control panel'),
 ('https://images.pexels.com/photos/35072822/pexels-photo-35072822/free-photo-of-technician-working-inside-industrial-electrical-panel.jpeg?auto=compress&dpr=1&h=750&w=1260','Technician working inside an industrial electrical panel')
]
def prodgrid(n=4,desc=False): return '<div class="grid g4">'+''.join(f'<a href="products.html" class="pcard rv" style="--d:{i*70}ms">{ph("Product image",img=PRODUCT_IMAGES[i][0],alt=PRODUCT_IMAGES[i][1])}<div class="pb"><h3>{t}</h3><p>{d}</p><span class="go">{ic("arrow")}</span></div></a>' for i,(t,d) in enumerate(PROD[:n]))+'</div>'
FEAT=[('shield','High Reliability','Engineered for long-term performance'),('bolt','Standards Compliant','IEC / IS compliant designs'),('gear','Custom Solutions','Built to meet project-specific needs'),('user','End-to-End Support','From design to commissioning')]
strip='<section class="strip"><div class="wrap sg">'+''.join(f'<div class="si rv" style="--d:{i*70}ms">{ic(a)}<div><b>{b}</b><small>{c}</small></div></div>' for i,(a,b,c) in enumerate(FEAT))+'</div></section>'
IND=[('factory','Manufacturing','Heavy and light industrial plants'),('bolt','Power & Utilities','Substations and distribution networks'),('grid','Commercial','Malls, offices and data centres'),('cube','Infrastructure','Airports, metros and water projects'),('cpu','Oil, Gas & Chemicals','Safe and rugged installations'),('gear','Renewables','Solar and wind integration')]
CTA=f'<section class="sec cta"><div class="wrap ctaw rv"><div><h2>Need a customised switchgear solution?</h2><p>Share your requirements and our engineers will get back with a tailored proposal.</p></div><div class="ctab"><a class="btn" href="contact.html">Get a Quote {ic("arrow")}</a><a class="btn ghost" data-wa="Hello, I need a quote for switchgear." href="#" target="_blank" rel="noopener">{ic("wa")} WhatsApp Us</a></div></div></section>'
pages={}
slides=[('Reliable Switchgear Solutions for<br>A Safer Tomorrow','Manufacturing high-performance, dependable and customised electrical switchgear for industrial, commercial and utility applications.'),('Engineered for Every<br>Power Distribution Need','From LV to MV, our panels are built to IEC / IS standards and tested for long service life.'),('Design. Build.<br>Commission. Support.','One partner for the complete life-cycle of your electrical switchgear project.')]
sl=''.join(f'<div class="slide{" on" if i==0 else ""}"><h1>{a}</h1><p>{b}</p></div>' for i,(a,b) in enumerate(slides))
home=f'''<section class="hero"><div class="wrap hg"><div class="ht">{sl}<div class="hb"><a class="btn" href="products.html">Explore Products {ic("arrow")}</a><a class="btn ghost" href="contact.html">Contact Us</a></div><div class="dots" id="dots"><i class="on"></i><i></i><i></i></div></div></div></section>{strip}
<section class="sec"><div class="wrap">{head("Our Products","Electrical Switchgear Solutions",'<a class="more" href="products.html">View All Products '+ic("arrow")+'</a>')}{prodgrid()}</div></section>
<section class="sec alt"><div class="wrap two"><div class="rv">{ph("Factory image")}</div><div class="rv"><p class="eyebrow">About Us</p><h2>A Trusted Partner in Power Distribution</h2><p>Alliance Electro Technic Pvt. Ltd. is a leading manufacturer of electrical switchgear, delivering reliable, safe and efficient power distribution solutions for a wide range of industries.</p><ul class="ticks"><li>{ic("check")}In-house design and manufacturing</li><li>{ic("check")}Rigorous testing and quality control</li><li>{ic("check")}Pan-India delivery and service</li></ul><a class="btn" href="about.html">Know More {ic("arrow")}</a></div></div></section>
<section class="stats"><div class="wrap sgrid"><div class="rv"><b data-n="25" data-s="+">0</b><span>Years of Experience</span></div><div class="rv"><b data-n="1500" data-s="+">0</b><span>Projects Delivered</span></div><div class="rv"><b data-n="300" data-s="+">0</b><span>Happy Clients</span></div><div class="rv"><b data-n="24" data-s="/7">0</b><span>Support</span></div></div></section>
<section class="sec"><div class="wrap">{head("Why Choose Us","Built on Engineering Excellence")}{cards([("shield","Quality Assured","Every panel passes stringent routine and type tests."),("gear","Fully Customisable","Designs tailored to your site and load requirements."),("award","Certified Processes","Standards-driven manufacturing and documentation."),("user","Expert Team","Experienced engineers from design to commissioning.")],"g4")}</div></section>
<section class="sec alt"><div class="wrap">{head("Industries","Serving Diverse Sectors")}{cards(IND[:6],"g3")}</div></section>
<section class="sec"><div class="wrap">{head("How We Work","Our Process")}<div class="steps">'''+''.join(f'<div class="step rv" style="--d:{i*80}ms"><b>{i+1}</b><h3>{t}</h3><p>{d}</p></div>' for i,(t,d) in enumerate([('Consult','Understand your requirements'),('Design','Engineering and drawings'),('Manufacture','Fabrication and assembly'),('Commission','Testing and handover')]))+f'''</div></div></section>
<section class="sec alt"><div class="wrap">{head("Testimonials","What Our Clients Say")}<div class="grid g3">'''+''.join(f'<blockquote class="card rv" style="--d:{i*70}ms"><p>"Placeholder testimonial. Replace with a genuine client review about product quality and support."</p><footer><b>Client Name</b><small>Company, City</small></footer></blockquote>' for i in range(3))+f'</div></div></section>{CTA}'
pages['index']=page('index','Reliable Switchgear Solutions',home)
pages['about']=page('about','About Us',f'''<section class="sec"><div class="wrap two"><div class="rv">{ph("Manufacturing facility")}</div><div class="rv"><p class="eyebrow">Who We Are</p><h2>A Trusted Partner in Power Distribution</h2><p>Alliance Electro Technic Pvt. Ltd. designs and manufactures electrical switchgear for industrial, commercial and utility customers. Replace this text with your company story.</p><p>Our focus on safety, reliability and customer support has made us a preferred supplier across industries.</p></div></div></section><section class="sec alt"><div class="wrap">{head("Our Foundation","Mission, Vision & Values")}{cards([("award","Mission","Deliver dependable power distribution equipment."),("cube","Vision","Be the most trusted switchgear brand in India."),("shield","Values","Safety, integrity, quality and service.")],"g3")}</div></section>{CTA}''',("About Us","Engineering reliable power distribution for decades."))
pages['products']=page('products','Our Products',f'''<section class="sec"><div class="wrap">{head("Range","Electrical Switchgear Solutions")}{prodgrid()}<div class="sp"></div>{cards([("bolt","Rated Voltage","Up to 33kV (edit as applicable)"),("shield","Protection","Relays, MCCBs, ACBs, VCBs"),("cpu","Monitoring","Meters, PLC and SCADA ready"),("gear","Enclosures","Powder-coated CRCA, IP rated")],"g4")}</div></section>{CTA}''',("Products","Switchgear and panels built for demanding applications."))
pages['industries']=page('industries','Industries We Serve',f'<section class="sec"><div class="wrap">{cards(IND,"g3")}</div></section>{CTA}',("Industries","Solutions tailored to every sector."))
pages['quality']=page('quality','Quality & Standards',f'''<section class="sec"><div class="wrap two"><div class="rv"><p class="eyebrow">Our Commitment</p><h2>Tested. Certified. Dependable.</h2><p>Every panel is built to IEC / IS standards and goes through routine testing before dispatch. Add your certifications below.</p><ul class="ticks"><li>{ic("check")}Raw material inspection</li><li>{ic("check")}In-process quality checks</li><li>{ic("check")}Final routine tests and documentation</li></ul></div><div class="rv">{ph("Testing lab image")}</div></div></section><section class="sec alt"><div class="wrap">{head("Certifications","Standards We Follow")}<div class="grid g4">'''+''.join(f'<div class="card rv" style="--d:{i*70}ms">{ph("Certificate")}<h3>Certification {i+1}</h3></div>' for i in range(4))+f'</div></div></section>{CTA}',("Quality","Uncompromising on safety and performance."))
jobs=['Electrical Design Engineer','Production Supervisor','Sales Engineer','Quality Inspector']
pages['careers']=page('careers','Careers',f'<section class="sec"><div class="wrap">{head("Open Positions","Join Our Team")}<div class="jobs">'+''.join(f'<div class="job rv"><div><h3>{j}</h3><p>Full-time &middot; Location, India</p></div><a class="btn sm" data-wa="Hello, I want to apply for the {j} position." href="#" target="_blank" rel="noopener">Apply {ic("arrow")}</a></div>' for j in jobs)+f'</div></div></section>',("Careers","Build your career in power engineering."))
pages['contact']=page('contact','Contact Us',f'''<section class="sec"><div class="wrap two top"><div class="rv"><p class="eyebrow">Get in Touch</p><h2>Let's discuss your project</h2><p class="row">{ic("pin")}<span>Your Address, City, State, India</span></p><p class="row">{ic("phone")}<a href="tel:+919999999999">+91 99999 99999</a></p><p class="row">{ic("mail")}<a href="mailto:info@example.com">info@example.com</a></p><a class="btn wab" data-wa="Hello, I would like to enquire about your products." href="#" target="_blank" rel="noopener">{ic("wa")} Chat on WhatsApp</a></div><form class="form rv" id="cf"><label>Name<input name="name" required autocomplete="name"></label><label>Phone<input name="phone" type="tel" required autocomplete="tel"></label><label>Product<select name="product">{''.join(f"<option>{t}</option>" for t,_ in PROD)}</select></label><label>Message<textarea name="msg" rows="4" required></textarea></label><button class="btn" type="submit">{ic("wa")} Send via WhatsApp</button></form></div></section><section class="sec alt"><div class="wrap">{ph("Map placeholder","map")}</div></section>''',("Contact","We reply quickly. Reach us any way you like."))
for k,v in pages.items(): open(k+'.html','w').write(v)
