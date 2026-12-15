/* Homepage case-study rows (Max 2026-11-30, Figma 152:930).
   Each row shows one image. While the mouse is over it, a montage of that project's
   images plays, and the cursor becomes the "Open" pill. Moving off returns to the
   first image. Motion (Max 12-01, session 18, picked from settle / dissolve / reveal): settle on
   every row: each image fades in while easing from 103% to 100%, then holds briefly.
   (Iris / cut / wipe were rejected earlier the same day as too cute.)
   Touch screens and reduced motion: no montage, no custom cursor; the image is a link.
   Video frames (Max 12-13, Fandom row): an .mp4 in data-montage plays muted from the start
   for STEP only (a snippet, same time as a still), then the montage moves on. */
(function(){
  const canHover=matchMedia('(hover:hover) and (pointer:fine)').matches;
  const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
  const STEP=1200;   // ms from one image to the next (Max 12-13: quicker again; was 1800, before that 2800)
  const DUR=850;     // ms each image's entrance takes (was 1200)
  const DELAY=300;                                        // ms after hover before the first image starts
  document.querySelectorAll('.hm').forEach(link=>{
    const cover=link.querySelector('.hm-cover');
    const pill=link.querySelector('.hm-cursor');
    const urls=(link.dataset.montage||'').split(',').filter(Boolean);
    let frames=null,i=-1,z=2,timer=null,first=null,leave=null;
    const isVid=u=>/\.mp4(\?|$)/i.test(u);

    // The row image stays underneath. Montage frames (fetched on the first hover) play on
    // top of it; the last frame is a copy of the row image so the loop comes back round.
    function build(){
      frames=urls.concat([cover.currentSrc||cover.src]).map(u=>{let im;
        if(isVid(u)){im=document.createElement('video');im.muted=true;im.playsInline=true;im.preload='auto';
          im.setAttribute('muted','');im.setAttribute('playsinline','');im.src=u;}
        else{im=new Image();im.alt='';im.decoding='async';im.src=u;}
        im.className='hm-frame';im.setAttribute('aria-hidden','true');link.insertBefore(im,pill);return im;});
    }
    function show(n){
      i=n;const el=frames[i];el.style.zIndex=++z;
      if(el.tagName==='VIDEO'){try{el.currentTime=0;}catch(e){}const pr=el.play();if(pr)pr.catch(()=>{});}
      el.classList.remove('on');void el.offsetWidth;el.classList.add('on');   // restart its motion
      if(el._a)el._a.cancel();
      el._a=el.animate([{opacity:0,transform:'scale(1.03)'},{opacity:1,transform:'scale(1)'}],
                       {duration:DUR,easing:'cubic-bezier(.33,0,.2,1)',fill:'forwards'});
      setTimeout(()=>{if(frames[i]===el)frames.forEach(f=>{if(f!==el){f.classList.remove('on');if(f._a){f._a.cancel();f._a=null;}if(f.tagName==='VIDEO')f.pause();}});},DUR+80);   // only after the new one fully covers
    }
    // How long a frame stays before the next: stills STEP; a video until it has played through.
    // Max 12-13: videos no longer play through; each shows a STEP-long snippet like a still.
    function hold(el){return STEP;}
    function next(n){show(n);timer=setTimeout(()=>next((i+1)%frames.length),hold(frames[n]));}
    function start(){
      if(!frames)build();
      clearTimeout(leave);link.classList.remove('hm-leaving');
      clearTimeout(timer);clearTimeout(first);
      first=setTimeout(()=>next(0),DELAY);
    }
    function stop(){
      clearTimeout(timer);clearTimeout(first);timer=null;
      if(!frames)return;
      link.classList.add('hm-leaving');           // fade whatever is showing back to the row image
      leave=setTimeout(()=>{link.classList.remove('hm-leaving');frames.forEach(f=>{f.classList.remove('on');f.style.zIndex='';if(f._a){f._a.cancel();f._a=null;}if(f.tagName==='VIDEO')f.pause();});i=-1;z=2;},400);
    }

    if(canHover){
      link.classList.add('hm-live');
      let tx=0,ty=0,x=0,y=0,raf=0,inside=false;
      const loop=()=>{x+=(tx-x)*.28;y+=(ty-y)*.28;pill.style.transform=`translate(${x}px,${y}px) translate(-50%,-50%)`;
        raf=(inside||Math.abs(tx-x)+Math.abs(ty-y)>.5)?requestAnimationFrame(loop):0;};
      link.addEventListener('pointerenter',e=>{const r=link.getBoundingClientRect();tx=x=e.clientX-r.left;ty=y=e.clientY-r.top;inside=true;
        link.classList.add('hm-hover');if(!raf)raf=requestAnimationFrame(loop);if(!reduce)start();});
      link.addEventListener('pointermove',e=>{const r=link.getBoundingClientRect();tx=e.clientX-r.left;ty=e.clientY-r.top;if(!raf)raf=requestAnimationFrame(loop);});
      link.addEventListener('pointerleave',()=>{inside=false;link.classList.remove('hm-hover');stop();});
    }
  });
})();

/* Carousel Open pill (Max 2026-12-14): the same pill as the rows. It follows the pointer over a
   slide (the slide is the link) and hides over the play button, the arrows and the label, which
   keep the normal cursor. Touch screens: no pill. */
(function(){
  if(!matchMedia('(hover:hover) and (pointer:fine)').matches)return;
  const sl=document.querySelector('.hc-slider'),pill=sl&&sl.querySelector('.hc-cursor');
  if(!pill)return;
  sl.classList.add('hc-live');
  let tx=0,ty=0,x=0,y=0,raf=0,on=false;
  const loop=()=>{x+=(tx-x)*.28;y+=(ty-y)*.28;pill.style.transform=`translate(${x}px,${y}px) translate(-50%,-50%)`;
    raf=(on||Math.abs(tx-x)+Math.abs(ty-y)>.5)?requestAnimationFrame(loop):0;};
  function at(e,jump){const r=sl.getBoundingClientRect();tx=e.clientX-r.left;ty=e.clientY-r.top;if(jump){x=tx;y=ty;}
    const over=!!e.target.closest('.slide');
    if(over!==on){on=over;sl.classList.toggle('hc-on',on);}
    if(!raf)raf=requestAnimationFrame(loop);}
  sl.addEventListener('pointerenter',e=>at(e,true));
  sl.addEventListener('pointermove',e=>at(e,!on));
  sl.addEventListener('pointerleave',()=>{on=false;sl.classList.remove('hc-on');});
})();
