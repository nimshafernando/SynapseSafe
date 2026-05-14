const Store={
  parseJson(key, fallback){
    try{
      const raw=localStorage.getItem(key)
      if(!raw)return fallback
      return JSON.parse(raw)
    }catch(e){
      console.warn(`Failed to parse ${key}, resetting`, e)
      localStorage.removeItem(key)
      return fallback
    }
  },
  getVideos(){
    const s=this.parseJson('ss_videos', null)
    if(s)return s
    const seed=[
      {id:1,title:'Understanding Your Body',emoji:'🌱',age:'Ages 5–8',dur:'4:30',cat:'free',desc:'An introduction to the human body for young learners.',videoId:'uZGamD9y0fk',thumbnail:'/images/pic1.jpeg',views:1240,creatorName:'Dr. Maya Holt',creatorBio:'Child safety educator sharing gentle body awareness tips.'},
      {id:2,title:'Growing Up & Changes',emoji:'🌸',age:'Ages 8–12',dur:'6:15',cat:'free',desc:'Understanding physical and emotional changes during growth.',videoId:'EPqrhcldQWM',thumbnail:'/images/pic2.jpeg',views:980,creatorName:'Samira Lee',creatorBio:'Youth wellness coach helping kids feel confident during change.'},
      {id:3,title:'Staying Safe Online',emoji:'🛡️',age:'Ages 6–10',dur:'5:00',cat:'free',desc:'How to stay safe and private while using the internet.',videoId:'p0YbN2kTWFs',thumbnail:'/images/pic3.jpg',views:875,creatorName:'Marcus Ray',creatorBio:'Digital safety guide teaching smart online habits.'},
      {id:4,title:'Puberty: What to Expect',emoji:'⭐',age:'Ages 10–14',dur:'8:45',cat:'premium',desc:'A comprehensive guide to puberty for preteens.',views:2100,creatorName:'Ava Brooks',creatorBio:'Family health educator supporting healthy growth conversations.'},
      {id:5,title:'Healthy Relationships',emoji:'💚',age:'Ages 10–14',dur:'7:20',cat:'premium',desc:'Understanding what makes a relationship healthy and respectful.',views:1850,creatorName:'Liam Patel',creatorBio:'Relationship coach helping families build trust and respect.'},
      {id:6,title:'Consent & Boundaries',emoji:'🤝',age:'Ages 9–13',dur:'6:50',cat:'premium',desc:'Teaching kids about personal boundaries and consent.',views:1420,creatorName:'Nina Cruz',creatorBio:'Safety advocate teaching kids how to say yes and no safely.'},
      {id:7,title:'Emotions & Identity',emoji:'🧠',age:'Ages 8–12',dur:'5:40',cat:'premium',desc:'Exploring emotions, identity and self-expression.',views:1100,creatorName:'Theo Grant',creatorBio:'Wellness storyteller guiding kids through feelings and identity.'},
      {id:8,title:'Talking with Trusted Adults',emoji:'💬',age:'Ages 6–10',dur:'4:10',cat:'premium',desc:'How to open up to parents and trusted adults.',views:760,creatorName:'Maya Kim',creatorBio:'Support coach helping kids share their thoughts with grown-ups.'},
    ]
    this.saveVideos(seed);return seed
  },
  saveVideos(v){localStorage.setItem('ss_videos',JSON.stringify(v))},
  addVideo(v){
    const all=this.getVideos(),id=all.length?Math.max(...all.map(x=>x.id))+1:1
    const nv={...v,id,views:0};all.unshift(nv);this.saveVideos(all);return nv
  },
  updateVideo(id,d){
    const all=this.getVideos(),i=all.findIndex(v=>v.id===id)
    if(i>-1){all[i]={...all[i],...d};this.saveVideos(all);return all[i]}
    return null
  },
  deleteVideo(id){this.saveVideos(this.getVideos().filter(v=>v.id!==id))},
  incrementView(id){
    const all=this.getVideos(),i=all.findIndex(v=>v.id===id)
    if(i>-1){all[i].views=(all[i].views||0)+1;this.saveVideos(all)}
  },
  getUsers(){
    const rawUsers=this.parseJson('ss_users', [])
    const users = rawUsers.map(u => ({
      chatUsage:0,
      videoProgress:{},
      ...u
    }))
    if(!users.find(u=>u.email==='admin@synapsesafe.com'))
      users.push({id:0,name:'Admin',email:'admin@synapsesafe.com',password:'admin123',role:'admin',plan:'premium',chatUsage:0,videoProgress:{}})
    if(!users.find(u=>u.email==='premium@example.com'))
      users.push({id:Date.now(),name:'Premium User',email:'premium@example.com',password:'premium123',role:'user',plan:'premium',chatUsage:0,videoProgress:{}})
    localStorage.setItem('ss_users',JSON.stringify(users));return users
  },
  saveUsers(u){localStorage.setItem('ss_users',JSON.stringify(u))},
  addUser(u){
    const users=this.getUsers(),nu={...u,id:Date.now(),role:'user',plan:'free',chatUsage:0,videoProgress:{}}
    users.push(nu);this.saveUsers(users);return nu
  },
  findUser(email,pw){return this.getUsers().find(u=>u.email===email&&u.password===pw)||null},
  findByEmail(email){return this.getUsers().find(u=>u.email===email)||null},
  updateUser(id, updates){
    const users=this.getUsers(),i=users.findIndex(u=>u.id===id)
    if(i>-1){users[i]={...users[i],...updates};this.saveUsers(users);const session=this.getSession();if(session&&session.id===id){this.setSession(users[i])}return users[i]}
    return null
  },
  getVideoProgress(){
    return this.parseJson('ss_video_progress', {})
  },
  getVideoProgressFor(id){
    return this.getVideoProgress()[id]||0
  },
  setVideoProgress(id, percent){
    const progress=this.getVideoProgress();
    progress[id]=Math.max(0,Math.min(100,Math.round(percent)));
    localStorage.setItem('ss_video_progress',JSON.stringify(progress));
    return progress[id];
  },
  upgradePlan(userId){
    const users=this.getUsers(),i=users.findIndex(u=>u.id===userId)
    if(i>-1){users[i].plan='premium';this.saveUsers(users)}
  },
  getSession(){return this.parseJson('ss_session', null)},
  setSession(u){localStorage.setItem('ss_session',JSON.stringify(u))},
  clearSession(){localStorage.removeItem('ss_session')},
  getStats(){
    const vs=this.getVideos(),us=this.getUsers().filter(u=>u.role!=='admin'),pm=us.filter(u=>u.plan==='premium')
    return{totalVideos:vs.length,totalUsers:us.length,premiumUsers:pm.length,monthlyRevenue:(pm.length*4.99).toFixed(0),totalViews:vs.reduce((a,v)=>a+(v.views||0),0)}
  }
}
