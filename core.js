/* Pure game rules: no DOM and no external dependencies. */
(function(root){
  'use strict';
  const C=root.SilkContent, KEY='silk-road-adventure.v1', CAPACITY=16;
  const fresh=()=>({version:1,started:false,location:0,visited:[0],gold:180,food:70,water:80,condition:100,inventory:{silk:2,tea:2,porcelain:1},basis:{silk:24,tea:14,porcelain:18},profit:0,trades:0,collected:[],tasks:C.cities.map(()=>({decision:null,inquiry:false,sentence:false,reflection:'',journal:'',inquiryChoice:null})),usedEvents:[],pendingEvent:null,eventLog:[],final:['','','',''],finished:false,settings:{pinyin:true}});
  const clamp=(n,min=0,max=100)=>Math.min(max,Math.max(min,n));
  const cargo=s=>Object.values(s.inventory).reduce((a,b)=>a+b,0);
  const complete=(s,i)=>{const t=s.tasks[i];return t.decision!==null&&t.inquiry&&t.sentence&&t.reflection.trim().length>=8;};
  const progress=s=>Math.round(s.tasks.filter((_,i)=>complete(s,i)).length/5*100);
  const cost={food:10,water:14,condition:6};
  const canTravel=s=>s.started&&s.pendingEvent===null&&s.location<4&&complete(s,s.location)&&s.food>=cost.food&&s.water>=cost.water&&s.condition>cost.condition;
  function effects(s,e){Object.entries(e).forEach(([k,v])=>{s[k]=k==='gold'?Math.max(0,s[k]+v):clamp(s[k]+v,1);});}
  function afford(s,e){return !e.gold||s.gold+e.gold>=0;}
  function trade(s,id,direction,qty=1){
    if(!s.started||s.pendingEvent!==null)return {ok:false,message:'Finish the travel event before trading.'};
    const index=C.goods.indexOf(id),price=C.cities[s.location].prices[index];
    if(index<0||!Number.isInteger(qty)||qty<1)return {ok:false,message:'Choose a valid quantity.'};
    const owned=s.inventory[id]||0;
    if(direction==='buy'){
      if(cargo(s)+qty>CAPACITY)return {ok:false,message:'Your caravan holds 16 goods. Sell something to make space.'};
      if(s.gold<price*qty)return {ok:false,message:'You need more gold for this trade.'};
      s.gold-=price*qty;s.inventory[id]=owned+qty;s.basis[id]=(s.basis[id]||0)+price*qty;
    }else if(direction==='sell'){
      if(owned<qty)return {ok:false,message:'You do not have that many in your cargo.'};
      const basis=(s.basis[id]||0)/owned*qty,received=Math.floor(price*.8)*qty;
      s.gold+=received;s.profit+=received-basis;s.inventory[id]-=qty;s.basis[id]-=basis;
    }else return {ok:false,message:'Choose buy or sell.'};
    s.trades++;return {ok:true,message:direction==='buy'?'Added to your cargo.':'Trade complete. Your gold and cargo are updated.'};
  }
  function supply(s,type){
    const options={food:{cost:8,amount:20},water:{cost:6,amount:25},condition:{cost:10,amount:20}},o=options[type];
    if(!s.started||s.pendingEvent!==null||!o)return false;
    if(s.gold<o.cost||s[type]>=100)return false;
    s.gold-=o.cost;s[type]=clamp(s[type]+o.amount);return true;
  }
  function aid(s){
    if(s.pendingEvent!==null||!(s.food<10||s.water<14||s.condition<=6))return false;
    s.gold=Math.max(0,s.gold-8);s.food=Math.max(s.food,24);s.water=Math.max(s.water,32);s.condition=Math.max(s.condition,30);
    s.eventLog.push({title:'Community assistance',lesson:'Nearby residents shared essential supplies. The simulation always offers a way to continue.'});return true;
  }
  function travel(s,random=Math.random){
    if(!canTravel(s))return false;
    s.food-=10;s.water-=14;s.condition-=6;s.location++;if(!s.visited.includes(s.location))s.visited.push(s.location);
    let pool=C.events.map((_,i)=>i).filter(i=>!s.usedEvents.includes(i));if(!pool.length){s.usedEvents=[];pool=C.events.map((_,i)=>i);}
    const event=pool[Math.min(pool.length-1,Math.floor(random()*pool.length))];s.pendingEvent=event;s.usedEvents.push(event);return true;
  }
  function chooseEvent(s,index){
    if(s.pendingEvent===null)return false;
    const e=C.events[s.pendingEvent],choice=e.choices[index];if(!choice||!afford(s,choice.effect))return false;
    effects(s,choice.effect);s.eventLog.push({title:e.title,choice:choice.label,lesson:choice.lesson});s.pendingEvent=null;return choice;
  }
  function decide(s,index){
    const t=s.tasks[s.location],choice=C.cities[s.location].decision.choices[index];
    if(!s.started||s.pendingEvent!==null||t.decision!==null||!choice||!afford(s,choice.effect))return false;
    effects(s,choice.effect);t.decision=index;return choice;
  }
  function collect(s,id){if(!C.vocabulary.some(v=>v.id===id)||s.collected.includes(id))return false;s.collected.push(id);return true;}
  function finish(s){if(s.pendingEvent!==null||s.location!==4||!s.tasks.every((_,i)=>complete(s,i))||!s.final.every(t=>t.trim().length>=8))return false;s.finished=true;return true;}
  function load(storage){
    try{
      const raw=storage.getItem(KEY);if(!raw)return {state:fresh()};const x=JSON.parse(raw);
      if(x.version!==1||!Number.isInteger(x.location)||x.location<0||x.location>4||!Array.isArray(x.tasks)||x.tasks.length!==5)throw Error('Unsupported save');
      const s=fresh();['started','finished'].forEach(k=>s[k]=x[k]===true);s.location=x.location;
      for(const k of ['gold','food','water','condition','profit','trades']){if(!Number.isFinite(x[k])||(k!=='profit'&&x[k]<0))throw Error('Invalid resource');s[k]=['food','water','condition'].includes(k)?clamp(x[k]):x[k];}
      s.inventory={};s.basis={};C.goods.forEach(id=>{const n=x.inventory?.[id]||0,b=x.basis?.[id]||0;if(!Number.isInteger(n)||n<0||!Number.isFinite(b)||b<0)throw Error('Invalid cargo');s.inventory[id]=n;s.basis[id]=b;});if(cargo(s)>CAPACITY)throw Error('Invalid capacity');
      s.tasks=x.tasks.map(t=>({decision:Number.isInteger(t.decision)&&t.decision>=0&&t.decision<=2?t.decision:null,inquiry:t.inquiry===true,sentence:t.sentence===true,reflection:String(t.reflection||'').slice(0,3000),journal:String(t.journal||'').slice(0,6000),inquiryChoice:Number.isInteger(t.inquiryChoice)?t.inquiryChoice:null}));
      for(let i=0;i<s.location;i++)if(!complete(s,i))throw Error('Invalid route');
      s.visited=Array.from({length:s.location+1},(_,i)=>i);s.collected=Array.isArray(x.collected)?[...new Set(x.collected.filter(id=>C.vocabulary.some(v=>v.id===id)))]:[];
      s.pendingEvent=Number.isInteger(x.pendingEvent)&&C.events[x.pendingEvent]?x.pendingEvent:null;s.usedEvents=Array.isArray(x.usedEvents)?x.usedEvents.filter(i=>Number.isInteger(i)&&C.events[i]):[];
      s.eventLog=Array.isArray(x.eventLog)?x.eventLog.slice(-50).map(e=>({title:String(e.title||'').slice(0,200),choice:String(e.choice||'').slice(0,200),lesson:String(e.lesson||'').slice(0,800)})):[];
      s.final=Array.isArray(x.final)&&x.final.length===4?x.final.map(t=>String(t).slice(0,3000)):['','','',''];s.settings.pinyin=x.settings?.pinyin!==false;
      if(s.finished&&(!s.tasks.every((_,i)=>complete(s,i))||!s.final.every(t=>t.trim().length>=8)))s.finished=false;
      return {state:s};
    }catch(error){return {state:fresh(),error:'Your saved progress could not be read. A fresh journey is ready; the old save stays untouched until you start.'};}
  }
  root.SilkGame={KEY,CAPACITY,fresh,clamp,cargo,complete,progress,cost,canTravel,effects,afford,trade,supply,aid,travel,chooseEvent,decide,collect,finish,load};
})(typeof window!=='undefined'?window:globalThis);
