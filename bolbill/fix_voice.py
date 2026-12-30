from pathlib import Path
import shutil

app = Path(__file__).with_name("app.py")
code = app.read_text(encoding="utf-8")

VOICE = '''const Speech=window.SpeechRecognition||window.webkitSpeechRecognition;
if(!Speech){$("talk").hidden=true;$("status").textContent="Voice works in Chrome. You can type your order."}
else{
  const button=$("talk");
  let mic=null, held=false, delay=null, limit=null;
  const finish=(m,message)=>{
    if(mic!==m) return;
    mic=null;clearTimeout(limit);$("go").disabled=false;button.textContent="Hold to talk";
    $("status").textContent=message||($("text").value?"Check the words, then press Show my bill.":"Nothing heard. Hold the button while you speak.");
  };
  const release=()=>{
    const wasHeld=held;held=false;clearTimeout(delay);
    const m=mic;
    if(!m){if(wasHeld)$("status").textContent="Press and hold the button while you speak.";return}
    button.textContent="Finishing…";
    m.stop();
    setTimeout(()=>{if(mic===m){m.abort();finish(m)}},1500);
  };
  const begin=()=>{
    if(!held||mic||$("text").disabled) return;
    const m=mic=new Speech();let problem="";
    m.lang="en-IN";m.interimResults=true;m.continuous=!/Android/i.test(navigator.userAgent);
    clear();$("text").value="";$("go").disabled=true;$("status").textContent="";button.textContent="Listening… release when done";
    m.onresult=e=>{if(mic===m)$("text").value=Array.from(e.results).map(r=>r[0].transcript).join(" ")};
    m.onerror=e=>{if(e.error!=="aborted")problem=e.error==="not-allowed"?"Allow the microphone, then hold the button again.":"Voice did not work ("+e.error+"). Try again or type."};
    m.onend=()=>finish(m,problem);
    try{m.start()}catch(e){finish(m,"Voice did not start. Try again or type.")}
    limit=setTimeout(release,20000);
  };
  const press=()=>{if(held)return;held=true;delay=setTimeout(begin,300)};
  button.style.webkitUserSelect="none";
  button.onpointerdown=e=>{
    e.preventDefault();
    if(e.button!==0) return;
    try{button.setPointerCapture(e.pointerId)}catch(_){}
    press();
  };
  button.oncontextmenu=e=>e.preventDefault();
  for(const name of ["pointerup","pointercancel","blur"]) window.addEventListener(name,release);
  document.addEventListener("visibilitychange",()=>{if(document.hidden)release()});
  button.onkeydown=e=>{if(e.key===" "){e.preventDefault();if(!e.repeat)press()}};
  button.onkeyup=e=>{if(e.key===" ")release()};
}
'''

if "Finishing…" in code:
    raise SystemExit("Already fixed.")
if code.count("const Speech=") != 1:
    raise SystemExit("Nothing changed. Could not find the voice code.")
start = code.index("const Speech=")
end = code.index('</script>"""', start)

shutil.copy(app, app.with_name("app_before_voice_fix.py"))
app.write_text(code[:start] + VOICE + code[end:], encoding="utf-8")
print("Voice button fixed.")