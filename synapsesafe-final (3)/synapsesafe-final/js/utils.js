function esc(s){return String(s||'').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&#39;')}

function showToast(msg,type=''){
  let t=document.getElementById('toast')
  if(!t){t=document.createElement('div');t.id='toast';t.className='toast';document.body.appendChild(t)}
  t.textContent=msg;t.className='toast show '+type
  clearTimeout(t._t);t._t=setTimeout(()=>t.classList.remove('show'),3200)
}

function openModal(id){document.getElementById(id)?.classList.add('open')}
function closeModal(id){document.getElementById(id)?.classList.remove('open')}

document.addEventListener('click',e=>{
  document.querySelectorAll('.mov').forEach(m=>{if(e.target===m)m.classList.remove('open')})
  const dd=document.getElementById('nav-dropdown')
  if(dd&&!dd.contains(e.target)) document.getElementById('dd-menu')?.classList.remove('open')
})

function doLogout(){
  Store.clearSession()
  showToast('Logged out')
  setTimeout(()=>window.location.href='/',500)
}

function toggleDropdown(){
  document.getElementById('dd-menu')?.classList.toggle('open')
}

function buildNav(){
  const el=document.getElementById('nav-auth')
  const linkContainer=document.getElementById('nav-links-container')
  if(!el)return
  const u=Store.getSession()
  if(u){
    if(linkContainer)linkContainer.innerHTML=''
    const init=esc(u.name[0].toUpperCase()),isPrem=u.plan==='premium'
    el.innerHTML=`
      <div class="nav-dropdown" id="nav-dropdown">
        <button class="nav-dd-btn" onclick="toggleDropdown()">
          <span class="nav-plan-pill ${isPrem?'premium':'free'}">${isPrem?'⭐ Premium':'Free'}</span>
          <div class="nav-avatar">${init}</div>
          <span class="nav-username">${esc(u.name)}</span>
          <svg width="12" height="12" viewBox="0 0 12 12" fill="none" style="margin-left:2px;opacity:.5"><path d="M2 4l4 4 4-4" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>
        </button>
        <div class="nav-dd-menu" id="dd-menu">
          <div class="dd-head">
            <div class="dd-av">${init}</div>
            <div>
              <div class="dd-name">${esc(u.name)}</div>
              <div class="dd-sub">${isPrem?'⭐ Premium member':'Free plan'}</div>
            </div>
          </div>
          ${u.role==='admin'?`<a href="/admin" class="dd-item"><span class="dd-icon">🛠️</span> Admin Panel <span style="margin-left:auto;opacity:.5;font-size:11px">↗</span></a><div class="dd-divider"></div>`:''}
          <a href="/learn" class="dd-item"><span class="dd-icon">🎓</span> My Videos</a>
          ${!isPrem?`<button class="dd-item dd-upgrade" onclick="window.location.href='/learn'"><span class="dd-icon">⭐</span> Upgrade to Premium</button>`:''}
          <div class="dd-divider"></div>
          <button class="dd-item dd-logout" onclick="doLogout()"><span class="dd-icon">🚪</span> Log out</button>
        </div>
      </div>`
  }else{
    if(linkContainer)linkContainer.innerHTML=`<a href="/" class="nav-link">Features</a><a href="/learn" class="nav-link">Get Safe</a><a href="/learn" class="nav-btn-protect">Get Protected</a>`
    el.innerHTML=`<a href="/login" class="nav-login">Log in</a><a href="/signup" class="nav-btn-signup">Sign up free</a>`
  }
}
