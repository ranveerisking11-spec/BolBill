PASSWORD_PAGE = HEAD + """<style>
details{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:.8rem 1rem;margin:.7rem 0}
summary{font-weight:700;cursor:pointer;padding:.3rem 0}
label{display:block;margin-top:.7rem;font-weight:600}
.msg{font-weight:600}
</style>
<h1>Account settings<small>What would you like to do?</small></h1>
<p><a href="/staff">← Back to orders</a></p>

<details data-url="/staff/password" data-done="Password changed. Refresh the page and log in with your new password.">
<summary>🔑 Change my password</summary>
<label>Password you use now<input type="password" name="current" autocomplete="current-password"></label>
<label>New password (at least 8 characters)<input type="password" name="new" autocomplete="new-password"></label>
<label>New password again<input type="password" name="again" autocomplete="new-password"></label>
<button class="main">Change password</button><p class="msg" role="status"></p></details>

<details data-url="/staff/username" data-done="Username changed. Refresh the page and log in with your new username.">
<summary>✏️ Change my username</summary>
<label>New username (3 to 20 letters or numbers, no spaces)<input name="username" autocomplete="off"></label>
<label>Password you use now<input type="password" name="current" autocomplete="current-password"></label>
<button class="main">Change username</button><p class="msg" role="status"></p></details>

<details data-url="/staff/users" data-done="Account created. Give the new person their username and password.">
<summary>👤 Add a new staff member</summary>
<label>Their username (3 to 20 letters or numbers, no spaces)<input name="username" autocomplete="off"></label>
<label>Their password (at least 8 characters)<input type="password" name="new" autocomplete="new-password"></label>
<label>Their password again<input type="password" name="again" autocomplete="new-password"></label>
<label>YOUR password, to confirm it is you<input type="password" name="current" autocomplete="current-password"></label>
<button class="main">Create account</button><p class="msg" role="status"></p></details>

<button id="show">Show passwords</button>
<script>
for(const box of document.querySelectorAll("details")){
  const msg=box.querySelector(".msg"), button=box.querySelector("button");
  button.onclick=async()=>{
    const data={};
    box.querySelectorAll("input").forEach(i=>data[i.name]=i.value);
    const say=t=>msg.textContent=t;
    if(Object.values(data).some(v=>!v)) return say("Please fill in every box.");
    if("username" in data && !/^[A-Za-z0-9_]{3,20}$/.test(data.username)) return say("Username: 3 to 20 letters or numbers, no spaces.");
    if("new" in data && data.new.length<8) return say("The new password needs at least 8 characters.");
    if("again" in data && data.again!==data.new) return say("The two new passwords do not match.");
    delete data.again;
    button.disabled=true;say("Saving…");
    try{await api(box.dataset.url,data);say("✅ "+box.dataset.done);box.querySelectorAll("input").forEach(i=>i.value="")}
    catch(e){say("⚠️ "+e.message)}
    button.disabled=false;
  };
}
document.getElementById("show").onclick=e=>{
  const hide=e.target.textContent==="Hide passwords";
  document.querySelectorAll("input[autocomplete$=password]").forEach(i=>i.type=hide?"password":"text");
  e.target.textContent=hide?"Show passwords":"Hide passwords";
};
</script>"""