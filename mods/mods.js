(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const account = window.pilotAccount;
  const {api} = account;
  const categories = ['Interface','Audio','Graphics','Accessibility','Gameplay','Tools','Other'];
  const labels = {mod:'Community mods',collection:'Community collections',library:'Subscriptions',mine:'My uploads'};
  const panel = $('panel');
  let tab = 'mod', data = [], direct = new Set(), library = [], page = 0, version = 0, panelVersion = 0;
  let more = false, busy = false, timer, slide = 0, synced = false;
  function el(tag, text, cls) {
    const node = document.createElement(tag);
    if (text !== undefined) node.textContent = text;
    if (cls) node.className = cls;
    return node;
  }
  function button(label, fn, cls) {
    const b = el('button',label,cls);
    b.type = 'button';
    b.onclick = fn;
    return b;
  }
  function feedback(text = '') {
    $('feedback').textContent = text;
    $('feedback').hidden = !text;
  }
  function report(e) {
    if (panel.open) $('error').textContent = e.message;
    else feedback(e.message);
  }
  function requirePilot() {
    if (account.user) return true;
    if(panel.open)close();
    account.open();
    return false;
  }
  function modal(title) {
    $('modal-title').textContent = title;
    $('body').replaceChildren();
    $('error').textContent = '';
    if (!panel.open) panel.showModal();
    panel.scrollTop = 0;
    return ++panelVersion;
  }
  function close() { ++panelVersion; panel.close(); }
  $('close').onclick = close;
  panel.oncancel = () => {++panelVersion;};
  panel.onclick = event => {
    if (event.target !== panel) return;
    const r=panel.getBoundingClientRect();
    if (event.clientX<r.left || event.clientX>r.right || event.clientY<r.top || event.clientY>r.bottom) close();
  };
  function packageType(row) {
    if (row.kind==='collection') return row.members + (row.members===1?' mod':' mods');
    return {preset:'In-game', source:'Source patch', zip:'Client ZIP'}[row.format];
  }
  const starters = {
    '-1':['ice-vector','Ice Vector · Speed dial and cyan hull segments'],
    '-2':['solar-relay','Solar Relay · Amber speed dial and angled power bars'],
    '-3':['mint-circuit','Mint Circuit · Mint and violet hull and shield dials']
  };
  // Show the downloadable designs while Home still serves the first starter set.
  // Never send a subscription or collection mutation for an unpublished item.
  const upcoming = [
    {id:-9,name:'Pink Kitty',file:'pink-kitty',description:'Fly with a kitten copilot, paw lights and live hull and shield gauges. Rose and blush colors carry through the station and settings.'},
    {id:-10,name:'Monochrome',file:'monochrome',description:'A grayscale station dashboard, compact flight strip and quiet menus. The game world and artwork keep their colors.'}
  ].map(theme=>({...theme,official:true,author:'SpaceCorps',kind:'mod',category:'Interface',format:'preset',preview:true}));
  let pending = [];
  function previewDownload(row) {
    const link=el('a','Download JSON','download');
    link.href=row.file+'.json';
    link.download=row.file+'.json';
    return link;
  }
  function images(row) {
    if (row.official && (row.id === -9 || row.id === -10)) {
      const file = row.id === -9 ? 'pink-kitty' : 'monochrome';
      return [
        {src:file+'-station.png',label:row.name+' · Station dashboard'},
        {src:file+'.png',label:row.name+' · Flight instruments'},
        {src:file+'-settings.png',label:row.name+' · Game settings'}
      ];
    }
    if(row.official && row.id===-8)return [
      {src:'vector-shop.png',label:'Vector · Supply depot with a custom quantity selector'},
      {src:'vector-review.png',label:'Vector · An order waiting for the pilot’s confirmation'},
      {src:'vector-assembly.png',label:'Vector · Fabrication and recipe costs'},
      {src:'vector-settings.png',label:'Vector · Five-channel mixer'},
      {src:'vector-minimap.png',label:'Vector · Flight controls and borderless radar'}
    ];
    if(row.official && row.id===-7)return [
      {src:'relay-shop.png',label:'Relay · Shop catalog and live prices'},
      {src:'relay-assembly.png',label:'Relay · Recipes and crafting costs'},
      {src:'relay-settings.png',label:'Relay · Sound and motion switches'},
      {src:'relay-map.png',label:'Relay · Galaxy sector index'},
      {src:'relay-chat.png',label:'Relay · Station channel history and message composer'},
      {src:'relay-minimap.png',label:'Relay · Flight chart and ship position'}
    ];
    if(row.official && row.id===-6)return [
      {src:'pulse-dashboard.png',label:'Pulse · Scripted station console and navigation tabs'},
      {src:'pulse-hangar.png',label:'Pulse · Cargo rows and equipment in the hangar'},
      {src:'pulse-flight.png',label:'Pulse · Clickable hull and shield gauges in flight'}
    ];
    if(row.official && row.id===-5)return [
      {src:'orbit-hangar.png',label:'Orbit · Hangar with inventory on the left'},
      {src:'orbit-dashboard.png',label:'Orbit · Dashboard and station navigation'},
      {src:'orbit-hud.png',label:'Orbit · Flight instruments and window controls'}
    ];
    if (row.official && (starters[row.id] || row.id===-4)) {
      return (row.id===-4?[-1,-2,-3]:[row.id]).map(id=>{
        const [file,label]=starters[id];
        return {src:file+'.png',label};
      });
    }
    const list=[];
    const asset=part=>account.asset(row.id,part)+'?v='+row.revision;
    if(row.cover)list.push({src:asset('cover'),label:row.name+' · Cover',cover:true});
    for(let i=1;i<=row.screenshots;i++)list.push({src:asset('images/'+i),label:row.name+' · Screenshot '+i});
    return list;
  }
  function placeholder() {return el('span','No screenshot','no-shot');}
  function art(row) {
    const first=images(row)[0];
    if(!first)return placeholder();
    const img=el('img');
    img.loading='lazy';
    img.alt=first.label;
    if(row.official && row.id>=-4)img.classList.add('flight');
    img.src=first.src;
    img.onerror=()=>img.replaceWith(placeholder());
    return img;
  }
  function gallery(body,row) {
    const shots=images(row);
    if(!shots.length)return;
    const figure=el('figure',undefined,'screens');
    if(row.official && row.id>=-4)figure.classList.add('flight-shots');
    const full=el('a');
    full.target='_blank';
    full.rel='noopener';
    const img=el('img');
    img.className='cover full-image';
    const caption=el('figcaption');
    const thumbs=el('div',undefined,'previews');
    function show(shot){
      img.src=full.href=shot.src;
      img.alt=shot.label;
      caption.textContent=shot.label+' · Open full size ↗';
      for(const [i,b] of [...thumbs.children].entries())b.setAttribute('aria-pressed',String(shot===shots[i]));
    }
    if(shots.length>1)for(const shot of shots){
      const thumb=el('img');
      thumb.src=shot.src;
      thumb.alt=shot.label;
      const b=button('',()=>show(shot));
      b.title=shot.label;
      b.append(thumb);
      thumbs.append(b);
    }
    show(shots.find(s=>!s.cover)||shots[0]);
    full.append(img,caption);
    figure.append(full,thumbs);
    body.append(figure);
  }
  function blocker(row) {
    const entry=library.find(r=>r.id===row.id);
    return library.find(r=>r.id===entry?.blockedBy);
  }
  function clashes(row) {
    return library.filter(r=>r.id!==row.id && !r.blockedBy && r.format==='preset' &&
      (row.incompatible?.includes(r.id) || r.incompatible?.includes(row.id) || row.targets?.some(t=>r.targets?.includes(t))));
  }
  function stats(row) {
    return row.subscribers.toLocaleString('en') + (row.subscribers===1?' subscriber':' subscribers');
  }
  function follow(row) {
    if(row.preview)return button('Preview',()=>details(row.id),'primary');
    const on = direct.has(row.id);
    const inherited = library.some(i=>i.id===row.id && i.via);
    const b = button(on?'✓ Subscribed':inherited?'+ Follow directly':'+ Subscribe',() => subscribe(row,!on),on?'following':'primary');
    b.setAttribute('aria-pressed',String(on));
    b.setAttribute('aria-label',(on?'Unsubscribe from ':'Subscribe to ')+row.name);
    b.title = on ? 'Unsubscribe' : inherited ? 'Keep this mod even if you leave the collection' : 'Subscribe';
    b.disabled = busy || (!!account.user && !synced);
    return b;
  }
  function spotlight() {
    const spot=$('spotlight');
    spot.replaceChildren();
    spot.hidden = tab!=='mod' || !data.length || !!$('query').value.trim() || !!$('category').value;
    if (spot.hidden) return;
    const count=Math.min(data.length,5);
    slide=slide%count;
    const row=data[slide];
    const main=el('div',undefined,'feature-copy');
    const actions=el('div',undefined,'actions');
    actions.append(follow(row),row.preview?previewDownload(row):button('View details',()=>details(row.id),'glass'));
    main.append(el('span',row.preview?'Next update  /  Interface':'Spotlight  /  '+row.category,'eyebrow'),el('h2',row.name),el('p',row.description || 'By '+row.author),actions);
    const bg=art(row);
    bg.loading='eager';
    if(bg.classList.contains('no-shot'))bg.hidden=true;
    spot.append(bg,main);
    if(count>1){
      const controls=el('div',undefined,'slides');
      for(let i=0;i<count;i++){
        const dot=button('',()=>{slide=i;spotlight();});
        dot.setAttribute('aria-label','Show '+data[i].name);
        dot.setAttribute('aria-pressed',String(i===slide));
        controls.append(dot);
      }
      spot.append(controls);
    }
  }
  function card(row) {
    const card=el('article');
    const open=button('',()=>details(row.id),'card-open');
    const visual=el('div',undefined,'visual');
    visual.append(art(row), el('span',row.category || 'Collection','tag'));
    if(row.format==='zip'||row.format==='source')visual.append(el('span','Manual','tag manual'));
    const copy=el('div',undefined,'card-copy');
    copy.append(el('h3',row.name),el('p',(row.official?'Official · ':'by ')+row.author+'  ·  '+packageType(row)));
    open.append(visual,copy);
    const actions=el('div',undefined,'card-actions');
    const inherited = library.find(r=>r.id===row.id && r.via);
    const parent=inherited && library.find(r=>r.id===inherited.via);
    const winner=blocker(row);
    actions.append(el('small',row.preview?'Next update':winner?'Paused by '+winner.name:parent?'Via '+parent.name:stats(row)),follow(row));
    card.append(open,actions);
    return card;
  }
  function render() {
    spotlight();
    $('gallery').replaceChildren(...data.map(card));
    $('more').hidden=!more;
    $('message').replaceChildren();
    if (!data.length) {
      const empty = tab==='library'?'Subscribe to a mod or collection to see it here.':
        tab==='mine'?'Your published mods and collections will appear here.':
        (tab==='collection'?'No matching collections.':'No matching mods.');
      $('message').append(el('p',empty));
    }
  }
  function setLibrary(result) {
    library=result.items;
    direct=new Set(result.direct);
    synced=true;
  }
  async function load(append=false) {
    const request=++version;
    const q=$('query').value.trim(), sort=$('sort').value;
    const category=$('category').value;
    const offset=append?page:0;
    $('more').hidden=true;
    if (!append) {
      data=[];
      slide=0;
      $('gallery').replaceChildren();
      $('spotlight').hidden=true;
    }
    $('message').textContent='Loading…';
    try {
      let result;
      if(tab==='library') {
        result={items:library.filter(r=>[r.name,r.author,r.description].join(' ').toLowerCase().includes(q.toLowerCase()))};
      } else if(tab==='mine') {
        const author=account.user.username;
        const both=await Promise.all(['mod','collection'].map(kind=>api('mods?'+new URLSearchParams({kind,author,q,sort}))));
        result={items:both.flatMap(r=>r.items).filter(item=>!item.official)};
      } else {
        result=await api('mods?'+new URLSearchParams({kind:tab,category,q,sort,offset}));
      }
      if(request!==version)return;
      more=!!result.more;
      page=offset+result.items.length;
      if(tab==='mod' && !append && !q && !category) {
        const original=result.items.some(r=>r.id===-1 && r.revision===1);
        pending=original?upcoming.filter(t=>!result.items.some(r=>r.id===t.id)):[];
      }
      const previews=tab==='mod' && (!category || category==='Interface')
        ?pending.filter(r=>[r.name,r.description,r.author].join(' ').toLowerCase().includes(q.toLowerCase())):[];
      data=append?[...data,...result.items]:[...previews,...result.items];
      render();
    } catch(e) {
      if(request===version)$('message').replaceChildren(el('p',e.message),button('Retry',()=>reload()));
    }
  }
  function switchTab(next, sync=false) {
    if((next==='mine'||next==='library')&&!requirePilot())return;
    tab=next;
    $('section-title').textContent=labels[tab];
    $('query').value='';
    $('category').value='';
    $('category').hidden=tab!=='mod';
    $('sort').hidden=tab==='library'||tab==='mine';
    $('sync').hidden=tab!=='library';
    for(const node of $('tabs').children){
      if(node.dataset.tab===tab)node.setAttribute('aria-current','page');
      else node.removeAttribute('aria-current');
    }
    feedback();
    return sync?reload():load();
  }
  async function reload() {
    const pilot=account.user;
    if(pilot) {
      try {
        const result=await api('mods/library');
        if(pilot!==account.user)return;
        setLibrary(result);
      } catch(e) {
        if(pilot!==account.user)return;
        synced=false;
        feedback('Could not sync subscriptions. Reload to try again.');
      }
    }
    await load();
  }
  async function mutate(fn) {
    if (!requirePilot()||busy) return;
    busy=true;
    $('error').textContent='';
    feedback();
    const who=account.user;
    const submit=panel.querySelector('[type=submit]');
    if(submit)submit.disabled=true;
    try{ await fn(who); }
    catch(e){if(who===account.user)report(e);}
    finally{busy=false;if(submit)submit.disabled=false;render();}
  }
  function subscribe(row,subscribed) {
    return mutate(async who=>{
      const result=await api('mods/library','PUT',{id:row.id,subscribed});
      if(who!==account.user)return;
      setLibrary(result);
      if(panel.open)close();
      await load();
      const still=library.some(i=>i.id===row.id);
      const paused=library.filter(r=>r.blockedBy && (r.blockedBy===row.id || r.id===row.id || r.via===row.id));
      if(subscribed && paused.length){
        feedback(row.name+' added to your subscriptions. '+paused.map(r=>r.name+' paused by '+(blocker(r)?.name||'#'+r.blockedBy)).join(' · '));
        return;
      }
      feedback(subscribed?row.name+' added to your subscriptions. '+(row.format==='preset'?'Saved for the next game client.':row.kind==='collection'?'Your library follows membership changes.':'Download and review the files before manual installation.'):
        still?'Direct subscription removed. A collection still includes this mod.':'Unsubscribed from '+row.name+'.');
    });
  }
  function compact(row, controls=[]) {
    const line=el('div',undefined,'mini');
    const copy=el('div');
    copy.append(el('strong',row.name),el('small',row.author+' · '+packageType(row)));
    line.append(art(row),copy,...controls);
    return line;
  }
  async function details(id) {
    const request=modal('Loading…');
    try {
      const preview=pending.find(r=>r.id===id);
      if(preview){
        $('modal-title').textContent=preview.name;
        const body=$('body');
        gallery(body,preview);
        body.append(el('p',preview.description,'description'),
          el('p','Preview for the next game update. You can download the source now. Subscriptions will open with the update.','notice'),
          previewDownload(preview));
        return;
      }
      const result=await api('mods/'+id);
      if(request!==panelVersion)return;
      const row=result.item;
      $('modal-title').textContent=row.name;
      const body=$('body');
      const collection=row.kind==='collection';
      const buttons=el('div',undefined,'actions');
      buttons.append(follow(row));
      if(!collection) {
        buttons.append(button('Add to collection',()=>addTo(row)));
        const link=el('a','Download '+(row.bytes/1024<1024?Math.ceil(row.bytes/1024)+' KiB':(row.bytes/1048576).toFixed(1)+' MiB'));
        link.href=account.asset(id,'file');
        link.className='download';
        buttons.append(link);
      }
      gallery(body,row);
      if(row.official && pending.length)body.append(el('p','Screenshots show the upcoming redesign. Subscribe now for the current version and get the redesign automatically with the next update.','notice'));
      if(row.format==='preset'){
        const targets=row.targets||[];
        if(targets.length>5 || targets.some(t=>t.startsWith('flight.'))){
          const details=el('details');
          details.append(el('summary','Mod #'+id+' · '+targets.length+(targets.length===1?' screen':' screens')));
          const label=t=>t==='map'?'Galaxy map':t==='hud'?'HUD':t.replaceAll('-',' ').replace(/^./,c=>c.toUpperCase());
          const station=targets.filter(t=>!t.startsWith('flight.'));
          const windows=targets.filter(t=>t.startsWith('flight.')).map(t=>t.slice(7));
          if(station.length)details.append(el('p',station.map(label).join(' · ')));
          if(windows.length)details.append(el('p','Flight windows · '+windows.map(label).join(' · ')));
          body.append(details);
        }else body.append(el('strong','Mod #'+id+' · '+targets.join(' / ')));
        if(row.incompatible?.length)body.append(el('p','Declared incompatible with '+row.incompatible.map(i=>'#'+i).join(', ')));
        const winner=blocker(row);
        const conflicts=clashes(row);
        if(winner)body.append(button('Paused by '+winner.name+' · View',()=>details(winner.id)));
        else if(conflicts.length)body.append(el('p','Subscribing directly will pause '+conflicts.map(r=>r.name).join(', ')+'.','notice'));
      }
      body.append(el('p',(row.official?'Official · ':'By ')+row.author+'  ·  '+stats(row)+'  ·  v'+row.revision+'  ·  '+new Date(row.updated*1000).toLocaleDateString()),
        el('p',row.description,'description'));
      if(row.official && (row.id===-6 || row.id===-7 || row.id===-8)){
        const kit=({'-6':'Pulse','-7':'Relay','-8':'Vector'})[row.id];
        const source=el('a','Download '+kit+' source (.zip)');
        source.href=kit.toLowerCase()+'-source.zip';
        const guide=el('a','Learn to code components');
        guide.href=row.id===-8?'create/#controls':row.id===-7?'create/#screens':'create/#code';
        const links=el('p');
        links.append(source,' · ',guide);
        body.append(links);
      }
      body.append(el('p',collection?'Following a collection syncs additions and removals. Direct subscriptions take priority, then the first compatible mod in the newest collection.':
        row.format==='preset'?'Auto-installs with the next compatible game client at Home. Newest direct subscription wins, then collection order. A conflict pauses the whole package until the winning mod is removed.':
        'Manual install. Review the files and instructions before using this community download. Subscription tracks it in your library. The game never runs these files automatically.','notice'));
      const source=library.find(i=>i.id===id)?.via;
      const parent=source && library.find(i=>i.id===source);
      if(parent)body.append(button('Included via '+parent.name,()=>details(parent.id)));
      body.append(buttons);
      if(collection) {
        body.append(el('h3',packageType(row)));
        for (const member of result.items) {
          body.append(compact(member,[button('View',()=>details(member.id))]));
        }
      }
      if(!row.official && row.author===account.user?.username){
        const owner=el('div',undefined,'actions owner');
        owner.append(button(collection?'Manage collection':'Update listing',()=>publish(row.kind,row,result.items)),
          button('Remove',()=>{
            if(!confirm('Remove '+row.name+' for all players?'))return;
            mutate(async who=>{
              await api('mods/'+id,'DELETE');
              if(who!==account.user)return;
              close(); await reload(); feedback('Removed '+row.name+'.');
            });
          },'danger'));
        body.append(owner);
      }
      const link=el('a','Report this item');
      link.href='mailto:support@spacecorpstechnology.com?subject='+encodeURIComponent('Report SpaceCorps Mods item '+id);
      const permalink=el('a','Link to this '+row.kind,'permalink');
      permalink.href='?item='+row.id;
      const links=el('div',undefined,'actions');
      links.append(permalink,link);
      body.append(links);
    } catch(e) { if(request===panelVersion)report(e); }
  }
  async function addTo(row) {
    if(!account.user){close();account.open();return;}
    const request=modal('Add to collection');
    $('body').append(button('Create collection',()=>publish('collection',null,[row]),'primary'));
    try {
      const mine=await api('mods?kind=collection&author='+encodeURIComponent(account.user.username));
      if(request!==panelVersion)return;
      for(const group of mine.items.filter(item=>!item.official)) {
        const add=button('Add',()=>mutate(async who=>{
          const {item,items}=await api('mods/'+group.id);
          if(request!==panelVersion||account.user!==who)return;
          if(items.some(entry=>entry.id===row.id))throw Error('Already in this collection.');
          await api('mods/'+item.id,'PUT',{kind:'collection',name:item.name,revision:item.revision,
            description:item.description,members:[...items.map(i=>i.id),row.id]});
          if(account.user!==who)return;
          close();await reload();feedback(row.name+' added to '+group.name+'.');
        }));
        add.disabled=group.members>=16;
        $('body').append(compact(group,[add]));
      }
    } catch(e){if(request===panelVersion)report(e);}
  }
  function base64(file) {
    return new Promise((resolve,reject)=>{
      const reader=new FileReader();
      reader.onerror=()=>reject(Error('Could not read the file.'));
      reader.onload=()=>resolve(reader.result.split(',')[1]);
      reader.readAsDataURL(file);
    });
  }
  async function thumbnail(file) {
    if(file.size>8*1024*1024)throw Error('Use an image smaller than 8 MiB.');
    const bitmap=await createImageBitmap(file);
    const canvas=el('canvas');
    const factor=Math.min(1,960/bitmap.width,540/bitmap.height);
    canvas.width=Math.max(1,Math.round(bitmap.width*factor));
    canvas.height=Math.max(1,Math.round(bitmap.height*factor));
    canvas.getContext('2d').drawImage(bitmap,0,0,canvas.width,canvas.height);
    bitmap.close();
    for (const quality of [0.83,0.72,0.58,0.44]) {
      const encoded=canvas.toDataURL('image/jpeg',quality).split(',')[1];
      if(encoded.length<=349520)return encoded;
    }
    throw Error('Try a smaller or less detailed picture.');
  }
  function publish(kind,original=null,initial=[]) {
    if(!requirePilot())return;
    const collection=kind==='collection';
    const request=modal(collection?(original?'Manage collection':'Create collection'):(original?'Update listing':'Upload mod'));
    $('body').append($('publish').content.cloneNode(true));
    const form=$('listing');
    const fields=form.elements;
    const picked=initial.slice();
    $('remove-gallery').hidden=!original?.screenshots;
    let previewVersion=0;
    async function previews() {
      const current=++previewVersion;
      $('thumbnails').replaceChildren();
      $('error').textContent='';
      try {
        if(fields.screenshots.files.length>4)throw Error('Choose at most four screenshots.');
        for(const file of [...fields.cover.files,...fields.screenshots.files]) {
          const img=el('img');
          img.src='data:image/jpeg;base64,'+await thumbnail(file);
          if(request!==panelVersion || current!==previewVersion)return;
          img.alt=file.name;
          $('thumbnails').append(img);
        }
      } catch(e) {if(request===panelVersion)report(e);}
    }
    fields.cover.onchange=previews;
    fields.screenshots.onchange=()=>{fields.clearImages.checked=false;previews();};
    fields.clearImages.onchange=()=>{if(fields.clearImages.checked)fields.screenshots.value='';previews();};
    fields.name.value=original?.name||'';
    fields.description.value=original?.description||'';
    for(const c of categories)fields.category.add(new Option(c,c));
    fields.category.value=original?.category||categories[0];
    $('file-panel').hidden=collection;
    $('members-panel').hidden=!collection;
    fields.file.required=!collection&&!original;
    if(original&&!collection)fields.file.parentElement.append(el('small','Leave blank to keep the current file. Replacements must use the same format.'));
    form.querySelector('[type=submit]').textContent=original?'Save changes':(collection?'Create collection':'Publish mod');
    if(collection){
      let candidates=[], findVersion=0, typing;
      function choose() {
        const chosen=$('selected'), results=$('candidates');
        chosen.replaceChildren();
        results.replaceChildren();
        picked.forEach((item,index)=>{
          const up=button('↑',()=>{picked.splice(index-1,0,picked.splice(index,1)[0]);choose();});
          up.setAttribute('aria-label','Move '+item.name+' up');
          up.disabled=index===0;
          const remove=button('Remove',()=>{picked.splice(index,1);choose();});
          chosen.append(compact(item,[up,remove]));
        });
        if(!picked.length)chosen.append(el('small','Choose up to 16 mods. You can also add them later.'));
        for(const candidate of candidates) {
          if(picked.some(p=>p.id===candidate.id))continue;
          const add=button('Add',()=>{picked.push(candidate);choose();});
          add.disabled=picked.length>=16;
          results.append(compact(candidate,[add]));
        }
        if(!results.children.length)results.append(el('small','No additional results. Try a different name.'));
      }
      async function find() {
        if(request!==panelVersion)return;
        const v=++findVersion;
        try {
          const result=await api('mods?q='+encodeURIComponent($('find').value.trim()));
          if(v!==findVersion||request!==panelVersion)return;
          candidates=result.items;
          choose();
        }catch(e){if(request===panelVersion)report(e);}
      }
      $('find').oninput=()=>{clearTimeout(typing);typing=setTimeout(find,220);};
      $('find').onkeydown=event=>{if(event.key==='Enter'){event.preventDefault();find();}};
      choose();find();
    }
    form.onsubmit=event=>{
      event.preventDefault();
      mutate(async who=>{
        const payload={kind,name:fields.name.value.trim(),description:fields.description.value.trim(),revision:original?.revision};
        if(collection)payload.members=picked.map(i=>i.id);
        else {
          payload.category=fields.category.value;
          const file=fields.file.files[0];
          payload.format=original?.format;
          if(file) {
            const ext=file.name.split('.').pop().toLowerCase();
            payload.format=({zip:'zip',json:'preset',scmod:'source'})[ext];
            if(!payload.format||file.size>8*1024*1024)throw Error('Select a supported file up to 8 MiB.');
            if(ext==='json' && file.size>65536)throw Error('Use a JSON package up to 64 KiB.');
            payload.file=await base64(file);
          }
        }
        if(fields.screenshots.files.length>4)throw Error('Choose up to four screenshots.');
        if(fields.cover.files[0])payload.cover=await thumbnail(fields.cover.files[0]);
        if(fields.clearImages.checked || fields.screenshots.files.length) {
          payload.screenshots=[];
          for (const file of fields.screenshots.files)payload.screenshots.push(await thumbnail(file));
        }
        if(who!==account.user||request!==panelVersion)return;
        await api(original?'mods/'+original.id:'mods',original?'PUT':'POST',payload);
        if(who!==account.user)return;
        close();
        await switchTab('mine',true);
        feedback(payload.name+(original?' updated.':' published.'));
      });
    };
    fields.name.focus();
  }
  for(const c of categories)$('category').add(new Option(c,c));
  $('upload').onclick=()=>publish('mod');
  $('collect').onclick=()=>publish('collection');
  for(const b of $('tabs').children)b.onclick=()=>switchTab(b.dataset.tab);
  $('filters').onsubmit=e=>{e.preventDefault();clearTimeout(timer);load();};
  $('query').oninput=()=>{clearTimeout(timer);timer=setTimeout(()=>load(),240);};
  $('category').onchange=$('sort').onchange=()=>load();
  $('more').onclick=()=>load(true);
  account.ready.then(()=>{
    let upload=new URLSearchParams(location.search).get('upload')==='1';
    function openUpload() {
      if(!upload)return;
      if(!account.user){account.open();return;}
      upload=false;
      history.replaceState(null,'',location.pathname);
      publish('mod');
    }
    window.addEventListener('pilotchange',()=>{
      if(panel.open)close();
      synced=false;direct.clear();library=[];feedback();
      if(!account.user && ['mine','library'].includes(tab))switchTab('mod');
      else reload();
      if(account.user)openUpload();
    });
    reload().then(()=>{
      const id=Number(new URLSearchParams(location.search).get('item'));
      if(upload)openUpload();
      else if(Number.isSafeInteger(id) && id!==0)details(id);
    });
  });
})();
