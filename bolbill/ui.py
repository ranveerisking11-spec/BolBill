"""BolBill screens, following the Figma design."""
from fastapi.responses import HTMLResponse

SNIPPET = r"""
<style>
:root,:root[data-theme=light]{--bg:#f8f7f0;--card:#fff;--ink:#172a21;--muted:#4b6055;--line:#bac9be;--soft:#e7f1e7;--g:#15563d;--btn:#15563d;--on:#fff;--voice:#103c2d;--warn:#fff1d6;--wt:#69470f}
:root[data-theme=dark]{--bg:#121b16;--card:#1b2922;--ink:#f4faf4;--muted:#b5cabd;--line:#55756a;--soft:#263d31;--g:#a8e4b8;--btn:#a8e4b8;--on:#103c2d;--voice:#1e4231;--warn:#3a2e19;--wt:#ffe0a3}
body{font-family:Inter,system-ui,sans-serif;background:var(--bg);color:var(--ink);padding-bottom:1rem}
[hidden]{display:none!important}
h1{background:none;color:var(--ink);padding:0;border:0;font-size:2.1rem;line-height:1.15}
h1 small{font-size:1.05rem;color:var(--muted);opacity:1}
.top{display:flex;justify-content:space-between;align-items:center;margin:-1rem -1rem 1rem;padding:12px 16px;background:var(--card);border-bottom:1px solid var(--line);font-size:1.4rem;font-weight:700}
button{min-height:48px;background:var(--card);color:var(--ink);border:1px solid var(--line)}
button.main,#confirm,button.pri{background:var(--btn);color:var(--on);border-color:var(--btn)}
button span{display:block}
.wide{display:block;width:100%;margin:.6rem 0}
.plain{background:none;border:0}
.step,.tag{color:var(--g);font-weight:600}
.voice{background:var(--voice);color:#c7e8d7;border-radius:20px;padding:16px;margin:1rem 0}
#talk{background:#d9ebc8;color:#103c2d;border:0;min-height:86px;font-size:1.5rem;width:100%}
#talk::after{content:"बोलने के लिए दबाएँ";display:block;font-size:1rem}
#talk.on::after{content:"रोकने के लिए फिर दबाएँ"}
.eg{display:block;width:100%;text-align:left;background:var(--soft);border:0}
.row,.box{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:1rem;margin:.6rem 0}
.row.warn,.warn{background:var(--warn);color:var(--wt)}
.soft{background:var(--soft);border-radius:10px;padding:.6rem .8rem;margin:.6rem 0}
.price{float:right;font-weight:700}.muted{color:var(--muted)}
.bar{position:sticky;bottom:0;display:flex;justify-content:space-between;align-items:center;margin:0 -1rem;padding:.5rem 1rem;background:var(--card);border-top:1px solid var(--line)}
.bar:has(#confirm[hidden]){display:none}
.tabs{display:flex;gap:6px}.tabs button{flex:1;background:var(--soft);border:0}.tabs button.sel{outline:2px solid var(--g)}
body:not([data-view=order]) .v-order,body:not([data-view=bill]) .v-bill,body:not([data-view=help]) .v-help{display:none!important}
body[data-view=choose] .v-choose{display:block!important}
@media(min-width:900px){body{max-width:66rem}.cols,.queue{display:grid;grid-template-columns:1fr 1fr;gap:1rem;align-items:start}}
body{overflow-x:clip}body[data-view=order],body.auth,body.staff{max-width:64rem}
.top{margin:-1rem calc(50% - 50vw) 1.25rem;padding:12px max(16px,calc(50vw - 31rem));gap:8px;font-size:1.25rem}
.top>span{margin-right:auto}.top>span svg{background:var(--btn);color:var(--on);width:36px;height:36px;padding:8px;border-radius:10px}
.top button{margin:0;font-size:1rem;padding:.4rem .5rem}
svg{width:1.2em;height:1.2em;vertical-align:-.22em;margin-right:.4em;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
#talk::after,#talk.on::after{content:none}
.bar{gap:1rem;margin:1rem calc(50% - 50vw) 0;padding:.6rem max(16px,calc(50vw - 31rem))}
.bar #total{flex:none;margin:0;text-align:left;font-size:1.5rem;white-space:pre-line;line-height:1.2}
.bar #confirm{width:auto;margin:0;padding:.8rem 1.4rem}
.row button{margin:.4rem .3rem 0 0;padding:.5rem .8rem}
.eg,.links .wide,.more{text-align:left}.links{border-top:1px solid var(--line);margin-top:1rem}
.field{position:relative}.field button{position:absolute;right:4px;top:50%;transform:translateY(-50%);border:0;margin:0}
.wave{float:right;display:flex;gap:4px;align-items:center;height:36px}.wave i{width:4px;background:#6ea78e;border-radius:2px}
.hero{background:var(--voice);color:#f4faf4;border-radius:20px;padding:2rem;font-size:2.2rem;font-weight:700;line-height:1.2;display:none}
a.nav{display:inline-block;margin:1rem 1rem 0 0;font-weight:600}
@media(min-width:900px){body.auth{display:grid;grid-template-columns:1fr 1fr;gap:1rem 2rem;align-content:start}body.auth>.top{grid-column:1/-1}.hero{display:block;align-self:start}
body[data-view=bill]{display:grid;grid-template-columns:1fr 1fr;column-gap:1rem;align-content:start}body[data-view=bill]>*{grid-column:1/-1}
body[data-view=bill]>#bill{grid-column:1;grid-row:span 2}body[data-view=bill]>#delivery,body[data-view=bill]>.more{grid-column:2;align-self:start}}
/* bill alignment and bottom total */
.top>span{display:flex;align-items:center}
.bar{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(10px + env(safe-area-inset-bottom,0px));width:calc(100% - 24px);max-width:62rem;margin:0;padding:.7rem 1rem;border:1px solid var(--line);border-radius:16px;box-shadow:0 6px 24px rgba(0,0,0,.25);z-index:5}
body[data-view=bill]{padding-bottom:8rem}
#bill>.step{display:block;height:2rem;line-height:2rem}
@media(min-width:900px){
body[data-view=bill]>#bill{grid-row:auto}
body[data-view=bill]>#delivery{display:flex;flex-direction:column;align-self:stretch;margin:2.6rem 0 .6rem}
body[data-view=bill]>#delivery textarea{flex:1}
body[data-view=bill]>.more{grid-column:1/-1;justify-self:start}}
</style>
<script>
(()=>{
const $=id=>document.getElementById(id), body=document.body;
const el=(tag,cls,text)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(text)e.textContent=text;return e};
let lang="en";try{lang=localStorage.getItem("lang")||"en"}catch(e){}
const bi=(b,en,hi)=>{const i=en.match(/^[←✉📞] /);b.textContent=lang==="hi"?(i?i[0]:"")+hi:en;return b};
const btn=(cls,text,fn)=>{const b=el("button",cls,text);b.onclick=fn;return b};
const root=document.documentElement;
let theme=matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light";
try{theme=localStorage.getItem("theme")||theme}catch(e){}
const mode=btn("plain","",()=>{theme=theme==="dark"?"light":"dark";paint();try{localStorage.setItem("theme",theme)}catch(e){}});
const paint=()=>{root.dataset.theme=theme;mode.textContent=theme==="dark"?"☀ Light mode":"☾ Dark mode"};
const top=el("div","top"), path=location.pathname;
paint();top.append(el("span","",path.startsWith("/staff")?"🗃 BolBill Staff":"🛍 BolBill"));
if(!path.startsWith("/staff")) top.append(btn("plain",lang==="hi"?"English":"हिंदी",()=>{try{localStorage.setItem("lang",lang==="hi"?"en":"hi")}catch(e){}location.reload()}));
top.append(mode);body.prepend(top);
const title=document.querySelector("h1");
const heading=(a,b)=>{title.textContent=a;title.append(el("small","",b))};

const user=$("username"), pass=$("password");
if(user&&pass&&$("signup")){
  const login=$("login"), signup=$("signup"), submit=signup.onclick;
  user.placeholder="Enter username";pass.placeholder="Enter password";
  user.before(el("strong","","Username"));user.after(el("div","muted","3–20 letters, numbers or underscores."));
  pass.before(el("strong","","Password"));
  const show=btn("","Show",()=>{const h=pass.type==="password";pass.type=h?"text":"password";show.textContent=h?"Hide":"Show"});
  const field=el("div","field");pass.before(field);field.append(pass,show);field.after(el("div","muted","At least 8 characters."));
  login.classList.add("wide");signup.classList.add("wide");bi(login,"Log in","लॉग इन करें");
  const back=btn("wide","Back to log in",()=>set(false));signup.after(back);
  let creating;
  const set=c=>{creating=c;login.hidden=c;back.hidden=!c;signup.classList.toggle("main",c);bi(signup,"Create account","खाता बनाएँ");$("status").textContent="";
    c?heading("Create account","Choose a username and password to get started."):heading("Welcome to BolBill","Log in to order groceries for delivery.")};
  signup.onclick=()=>creating?submit():set(true);
  set(false);
  const card=el("div");card.append(...[...body.children].filter(e=>e!==top&&!/SCRIPT|STYLE/.test(e.tagName)));
  body.classList.add("auth");top.after(el("div","hero","Groceries, in your own words."),card);return;
}

if(path==="/messages"){
  $("list").hidden=true;heading("My messages","See what you sent and how the shop replied.");
  const mine=el("div");$("list").after(mine);
  api("/api/messages",null,"GET").then(all=>{
    if(!all.length) mine.append(el("div","soft","No messages yet. If something went wrong, send the shop a message."));
    for(const m of all){
      const card=el("div","box");card.append(el("div","tag",m.reply?"Staff replied":"Waiting for reply"),el("div","soft","You: "+m.text));
      if(m.reply) card.append(el("div","soft","Shop: "+m.reply));
      mine.append(card);
    }
    mine.append(bi(btn("wide","",()=>location.href="/?help"),"✉ Send a new message","नया संदेश भेजें"));
  }).catch(e=>mine.append(el("div","warn",e.message)));
  return;
}

if(path==="/staff"){
  $("list").hidden=true;body.classList.add("staff");title.before(el("div","step","Shop workspace"));
  document.querySelectorAll("p a").forEach(a=>a.parentElement.hidden=true);
  for(const [n,u] of [["Complaints","/staff/complaints"],["Account settings","/staff/password"]]){const a=el("a","nav",n);a.href=u;body.append(a)}
  heading("Delivery queue","Pack new orders, then mark them shipped when they leave the shop.");
  const tabs=el("div","tabs"), queue=el("div","queue");$("list").after(tabs,queue);
  const kinds=[["To pack","/api/orders","ready","Mark packed","पैक हो गया"],["Ready","/api/orders/ready","shipped","Mark shipped","भेज दिया"],["Shipped","/api/orders/shipped"]];
  let sel=0, last="";
  const load=async()=>{
    try{
      const data=await Promise.all(kinds.map(k=>api(k[1],null,"GET"))), now=JSON.stringify([sel,data]);
      if(now===last) return;last=now;tabs.textContent=queue.textContent="";
      kinds.forEach((k,i)=>tabs.append(btn(i===sel?"sel":"",k[0]+" "+data[i].length,()=>{sel=i;load()})));
      const k=kinds[sel];
      if(!data[sel].length) queue.append(el("div","soft","No orders here. New orders will appear on their own."));
      for(const o of data[sel]){
        const [items,address]=o.address!==undefined?[o.items,o.address]:o.items.split("\nDeliver to: ");
        const card=el("div",o.total?"box":"box warn");
        card.append(el("div","tag",o.total?k[0]:"Needs help"),el("h3","","#"+o.id),el("div","",items));
        if(address) card.append(el("strong","","Delivery address"),el("div","muted",address));
        if(o.total) card.append(el("strong","","Total ₹"+o.total));
        if(k[2]){
          const b=btn(sel?"wide":"wide pri","",async()=>{b.disabled=true;try{await api("/api/orders/"+o.id+"/"+k[2]);load()}catch(e){b.disabled=false;alert("Couldn’t update this order. Try again.")}});
          card.append(o.total?bi(b,k[3],k[4]):bi(b,"Done","हो गया"));
        }
        queue.append(card);
      }
    }catch(e){last="";queue.textContent="Lost connection. Retrying…"}
  };
  load();setInterval(load,3000);return;
}

const talk=$("talk"), text=$("text"), go=$("go");
if(!talk||!text||!go) return;
const status=$("status"), bill=$("bill"), delivery=$("delivery"), address=$("address"), confirm=$("confirm");
status.setAttribute("aria-live","polite");
const stepLabel=el("div","step");title.before(stepLabel);
const view=v=>{
  body.dataset.view=v;status.textContent="";
  stepLabel.textContent=v==="order"?"Step 1 of 2 · Add items":v==="help"?"":"Step 2 of 2 · Check bill";
  if(v==="order") heading("What do you need?","Say or type your order in Hindi, English, or both.");
  if(v==="bill") heading("Review your bill","Check your items and add a delivery address.");
  if(v==="help") heading("Shop help","Need help with an order? Call the shop or send a message.");
  scrollTo(0,0);
};

const cols=el("div","cols v-order"), voice=el("div","voice"), typed=el("div");
status.before(cols);
const wave=el("span","wave");for(const h of [6,12,22,14,30,36,26,14,22,12,6]){const i=el("i");i.style.height=h+"px";wave.append(i)}
voice.append(wave,el("strong","","Speak your order"),talk,el("div","","Tap once to start, speak, then tap again to stop."));
text.placeholder="Example: 2 kg sugar, 1 large Surf packet";
typed.append(el("strong","","Or type your order"),text,el("div","step","Tap an example to try it"));
for(const x of ["do kilo cheeni aur ek bada Surf packet","1 kg chawal"]) typed.append(btn("eg","→ "+x,()=>{text.value=x;clear()}));
go.classList.add("wide");bi(go,"Show my bill","मेरा बिल दिखाएँ");typed.append(go);cols.append(voice,typed);

const links=el("div","v-order links");
links.append(btn("wide plain","📞 Shop help",()=>view("help")),btn("wide plain","✉ My messages",()=>location.href="/messages"),btn("wide plain","Log out",()=>location.href="/logout"));
const old=document.querySelector('a[href="/messages"]');if(old) old.parentElement.hidden=true;

const chooser=el("div","v-choose");chooser.hidden=false;chooser.style.display="none";
bill.classList.add("v-bill");delivery.classList.add("v-bill","box");
delivery.querySelector("h2")?.replaceWith(el("strong","","Delivery address"));
delivery.append(el("div","muted","At least 10 characters. Add a nearby landmark."));
const more=btn("plain v-bill more","← Add more items",()=>view("order"));
const bar=el("div","bar v-bill"), total=$("total");
bi(confirm,"Confirm order","ऑर्डर भेजें");bar.append(total,confirm);

const help=el("div","v-help"), call=$("help"), box=$("complaint");
call.classList.add("wide");bi(call,"📞 Call staff","दुकान को बुलाएँ");
help.append(btn("plain","← Back to order",()=>view("order")),call);
if(box){
  if(box.previousElementSibling?.tagName==="H2") box.previousElementSibling.remove();
  const send=$("send"), card=el("div","box");send.classList.add("wide","pri");bi(send,"Send message","संदेश भेजें");
  box.placeholder="Write your complaint here";
  card.append(el("strong","","Tell us what went wrong"),box,el("div","muted","Add your order number if you have it."),send,$("sent"));help.append(card);
}
help.append(btn("wide plain","✉ My messages",()=>location.href="/messages"));
status.after(chooser,bill,delivery,more,help,links,bar);

const money=n=>"₹"+Math.round(n*100)/100;
const step=c=>c.unit==="kg"||c.unit==="dozen"?0.5:1;
const good=l=>l.pick&&l.quantity>0&&l.quantity<=100&&Number.isInteger(l.quantity/step(l.pick));
const pick=(l,c)=>{l.pick=c;if(c.quantity!=null)l.quantity=c.quantity};
update=()=>{
  const done=lines.filter(good), sum=done.reduce((t,l)=>t+l.pick.price*l.quantity,0);
  total.textContent="Total\n"+money(sum);total.dataset.sum=money(sum);
  confirm.hidden=delivery.hidden=!done.length;confirm.disabled=false;
};
const render=()=>{
  bill.textContent=chooser.textContent="";
  const open=lines.find(l=>!l.pick&&l.choices.length);
  chooser.style.display="";
  if(open){
    view("choose");heading("Which one?","You said “"+open.said+"”. Pick the one you want.");
    const card=el("div","box");
    for(const c of open.choices) card.append(btn("wide",c.name+" · "+money(c.price)+" / "+c.unit,()=>{pick(open,c);render()}));
    chooser.append(btn("plain","← Back to order",()=>view("order")),card,bi(btn("wide plain","",()=>{lines.splice(lines.indexOf(open),1);render()}),"Skip this item","यह सामान छोड़ें"));
    return;
  }
  view("bill");
  bill.append(el("strong","step",lines.filter(l=>l.pick).length+" items in your bill"));
  if(!lines.length) bill.append(el("div","soft","Nothing in your bill yet. Add an item first."));
  lines.forEach((l,i)=>{
    const c=l.pick, row=el("div",c?"row":"row warn");bill.append(row);
    if(!c){row.append(el("strong","","Not added: "+l.said),el("div","",l.problem||"The shop couldn’t match this item. You can still send your order."));return}
    const add=(t,fn)=>row.append(btn(t==="Remove"?"plain":"",t,()=>{fn();render()}));
    row.append(el("span","price",money(c.price*l.quantity)),el("strong","",c.name),el("div","muted",money(c.price)+" per "+c.unit));
    if(!good(l)) row.append(el("div","warn",l.quantity>100?"Online limit is 100. Change it or call staff.":"This is sold in steps of "+step(c)+"."));
    add("− Less",()=>{const s=step(c);l.quantity=Math.min(100,Math.max(s,Math.ceil(l.quantity/s-1)*s))});
    row.append(el("strong",""," "+l.quantity+" "+c.unit+" "));
    add("+ More",()=>{const s=step(c);l.quantity=Math.min(100,Math.floor(l.quantity/s+1)*s)});
    add("Remove",()=>lines.splice(i,1));
    if(l.choices.length>1) add("→ Change choice",()=>l.pick=null);
  });
  update();
};
go.onclick=async()=>{
  clear();go.disabled=text.disabled=true;status.textContent="Making your bill…";
  try{
    lines=await api("/api/read",{text:text.value});
    for(const l of lines) if(l.choices.length===1) pick(l,l.choices[0]);
    if(lines.length) render(); else status.textContent="No items found. Speak or type an item, then try again.";
  }catch(e){status.textContent=e.message}
  go.disabled=text.disabled=false;
};
confirm.onclick=async()=>{
  if(lines.some(l=>l.pick&&!good(l))) return alert("Please fix the quantities marked in your bill.");
  if(address.value.trim().length<10) return alert("Check your delivery address. Enter at least 10 characters.");
  confirm.disabled=true;status.textContent="Sending your order…";
  try{
    const r=await api("/api/orders",{address:address.value.trim(),lines:lines.filter(good).map(l=>({product:l.pick.product,quantity:l.quantity}))});
    const sum=total.dataset.sum;clear();text.value=address.value="";view("sent");stepLabel.textContent="";title.hidden=true;
    const card=el("div","box"), num=el("div","soft");
    num.append(el("div","muted","Order number"),el("h2","","#"+r.id),el("strong","","Total "+sum));
    const close=v=>{card.remove();title.hidden=false;view(v)};
    card.append(el("div","tag","✓ Sent to shop"),el("h1","","Order sent"),el("div","muted","Your shop has received your order and will pack it for delivery."),num,
      bi(btn("wide pri","",()=>close("order")),"← Back to order","ऑर्डर पेज पर जाएँ"),btn("wide plain","📞 Shop help",()=>close("help")));
    top.after(card);
  }catch(e){status.textContent="Order wasn’t sent. Your bill and address are still here. "+e.message;confirm.disabled=false;alert(status.textContent)}
};

const Speech=window.SpeechRecognition||window.webkitSpeechRecognition;
talk.onpointerdown=talk.onkeydown=talk.onkeyup=null;
if(Speech){
  let mic=null, limit;
  talk.textContent="🎙 Push to talk";
  const finish=(m,problem)=>{
    if(mic!==m) return;
    mic=null;clearTimeout(limit);go.disabled=false;talk.classList.remove("on");talk.textContent="🎙 Push to talk";
    status.textContent=problem||(text.value?"Check the words, then press Show my bill.":"Couldn’t hear you. Tap and try again, or type.");
  };
  const stop=()=>{const m=mic;if(!m)return;talk.textContent="Finishing…";m.stop();setTimeout(()=>{if(mic===m){m.abort();finish(m)}},1500)};
  talk.onclick=()=>{
    if(mic) return stop();
    if(text.disabled) return;
    const m=mic=new Speech();let problem="";
    m.lang="en-IN";m.interimResults=true;m.continuous=!/Android/i.test(navigator.userAgent);
    clear();text.value=status.textContent="";go.disabled=true;talk.classList.add("on");talk.textContent="Listening… tap to stop";
    m.onresult=e=>{if(mic===m)text.value=Array.from(e.results).map(r=>r[0].transcript).join(" ")};
    m.onerror=e=>{if(e.error!=="aborted")problem=e.error==="not-allowed"?"Allow the microphone, or type your order.":"Voice did not work ("+e.error+"). Try again or type."};
    m.onend=()=>finish(m,problem);
    try{m.start()}catch(e){finish(m,"Voice did not start. Try again or type.")}
    limit=setTimeout(stop,20000);
  };
  document.addEventListener("visibilitychange",()=>{if(document.hidden)stop()});
}
view(location.search==="?help"?"help":"order");
})();
</script>
<script>
(()=>{
const P={"🛍":"M5 8h14l-1 13H6zM9 10V7a3 3 0 0 1 6 0v3","🗃":"M4 4h16v4H4zM5 8v12h14V8M10 12h4","☀":"M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1 1M18 18l1 1M5 19l1-1M18 6l1-1","☾":"M20 14A8 8 0 1 1 10 4a7 7 0 0 0 10 10","📞":"M5 4h4l2 5-3 2a12 12 0 0 0 5 5l2-3 5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2","✉":"M3 6h18v12H3zM3 7l9 6 9-6","🎙":"M9 6a3 3 0 0 1 6 0v5a3 3 0 0 1-6 0zM5 11a7 7 0 0 0 14 0M12 18v3","←":"M19 12H5M11 6l-6 6 6 6","→":"M5 12h14M13 6l6 6-6 6","✓":"M5 12l5 5 9-11","−":"M5 12h14","+":"M5 12h14M12 5v14"};
const H={"Dark mode":"डार्क मोड","Light mode":"लाइट मोड","Welcome to BolBill":"BolBill में आपका स्वागत है","Log in to order groceries for delivery.":"सामान मँगाने के लिए लॉग इन करें।","Username":"यूज़रनेम","Password":"पासवर्ड","Enter username":"यूज़रनेम लिखें","Enter password":"पासवर्ड लिखें","3–20 letters, numbers or underscores.":"3–20 अक्षर, अंक या अंडरस्कोर।","At least 8 characters.":"कम से कम 8 अक्षर।","Show":"दिखाएँ","Hide":"छिपाएँ","Back to log in":"लॉग इन पर वापस","Create account":"खाता बनाएँ","Choose a username and password to get started.":"शुरू करने के लिए यूज़रनेम और पासवर्ड चुनें।","Groceries, in your own words.":"किराना, आपके अपने शब्दों में।","Step 1 of 2 · Add items":"चरण 1/2 · सामान जोड़ें","Step 2 of 2 · Check bill":"चरण 2/2 · बिल जाँचें","What do you need?":"आपको क्या चाहिए?","Say or type your order in Hindi, English, or both.":"अपना ऑर्डर हिंदी, अंग्रेज़ी या दोनों में बोलें या लिखें।","Speak your order":"अपना ऑर्डर बोलें","Push to talk":"बोलने के लिए दबाएँ","Listening… tap to stop":"सुन रहे हैं… रोकने के लिए दबाएँ","Tap once to start, speak, then tap again to stop.":"शुरू करने के लिए एक बार दबाएँ, बोलें, फिर दोबारा दबाएँ।","Or type your order":"या अपना ऑर्डर लिखें","Tap an example to try it":"आज़माने के लिए उदाहरण चुनें","Shop help":"दुकान से मदद","My messages":"मेरे संदेश","Log out":"लॉग आउट","Review your bill":"अपना बिल जाँचें","Check your items and add a delivery address.":"सामान जाँचें और डिलीवरी का पता लिखें।","Less":"कम","More":"ज़्यादा","Remove":"हटाएँ","Change choice":"पसंद बदलें","Delivery address":"डिलीवरी का पता","At least 10 characters. Add a nearby landmark.":"कम से कम 10 अक्षर। पास की कोई पहचान भी लिखें।","Add more items":"और सामान जोड़ें","Which one?":"कौन सा?","Back to order":"ऑर्डर पर वापस","Skip this item":"यह सामान छोड़ें","Order sent":"ऑर्डर भेज दिया","Sent to shop":"दुकान को भेजा गया","Order number":"ऑर्डर नंबर","Your shop has received your order and will pack it for delivery.":"दुकान को आपका ऑर्डर मिल गया है।","Call staff":"दुकान को बुलाएँ","Need help with an order? Call the shop or send a message.":"ऑर्डर में मदद चाहिए? दुकान को बुलाएँ या संदेश भेजें।","Tell us what went wrong":"बताइए क्या गड़बड़ हुई","Making your bill…":"आपका बिल बन रहा है…"};
let lang="en";try{lang=localStorage.getItem("lang")||"en"}catch(e){}
const staff=location.pathname.startsWith("/staff");
const R=[[/^(\d+) items in your bill$/,"आपके बिल में $1 सामान"],[/^Total(\s)/,"कुल$1"],[/^(₹[\d.]+) per (.+)$/,"$1 प्रति $2"],[/^You said “(.*)”\. Pick the one you want\.$/,"आपने कहा “$1”। अपनी पसंद चुनें।"],[/^Not added: (.*)$/,"नहीं जोड़ा गया: $1"]];
const tr=x=>lang!=="hi"||staff?x:H[x]||R.reduce((v,[a,b])=>v.replace(a,b),x);
const fix=n=>{
  if(n.nodeType===3){
    if(!n.parentNode||/SCRIPT|STYLE|TEXTAREA/.test(n.parentNode.tagName)) return;
    const k=Object.keys(P).find(k=>n.nodeValue.startsWith(k+" "));
    const raw=k?n.nodeValue.slice(k.length+1):n.nodeValue, out=tr(raw);
    if(k){const v=document.createElementNS("http://www.w3.org/2000/svg","svg"),p=document.createElementNS(v.namespaceURI,"path");v.setAttribute("viewBox","0 0 24 24");p.setAttribute("d",P[k]);v.append(p);n.before(v)}
    if(out!==n.nodeValue) n.nodeValue=out;
  }else if(n.nodeType===1){
    if(n.placeholder&&tr(n.placeholder)!==n.placeholder) n.placeholder=tr(n.placeholder);
    if(n.tagName!=="svg") [...n.childNodes].forEach(fix);
  }
};
new MutationObserver(list=>list.forEach(m=>m.type==="characterData"?fix(m.target):m.addedNodes.forEach(fix))).observe(document.body,{childList:true,subtree:true,characterData:true});
fix(document.body);
})();
</script>
"""


def setup(main):
    @main.app.get("/api/orders/shipped")
    def shipped_orders():
        _, rows = main.database("SELECT id, items, total, address FROM orders "
                                "WHERE status='shipped' ORDER BY id DESC LIMIT 20")
        return [{"id": r[0], "items": r[1], "total": r[2], "address": r[3]} for r in rows]

    @main.app.middleware("http")
    async def add_look(request, call_next):
        response = await call_next(request)
        if response.status_code != 200 or "text/html" not in response.headers.get("content-type", ""):
            return response
        page = b"".join([part async for part in response.body_iterator]).decode()
        return HTMLResponse(page + SNIPPET)