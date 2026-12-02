/* Homepage case-study rows (Max 2026-11-30, Figma 152:930).
   Each row shows one image. While the mouse is over it, a montage of that project's
   images plays, and the cursor becomes the "Open" pill. Moving off returns to the
   first image. Three motion styles to choose from, set by a class on the link:
     .hm-iris   (Alex AI)       each image opens as a soft-edged, fading circle from wherever the pointer is
     .hm-cut    (Fandom)        hard cuts, each image settling slowly from slightly larger
     .hm-wipe   (Client Brands) each image wipes in with a soft edge, from a different direction each time
   (12-01, Max: iris and cut slower, iris holds .5s longer and fades; wipe soft-edged from varying directions.)
   The soft edges are masks driven by the registered properties --hm-r / --hm-p (see styles.css).
   Touch screens and reduced motion: no montage, no custom cursor; the image is a link. */
(function(){
  const canHover=matchMedia('(hover:hover) and (pointer:fine)').matches;
  const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
  const STEP={iris:1650,cut:1300,wipe:1250};   // ms each image holds
  const DUR={iris:1300,cut:1200,wipe:1050};    // ms each image's entrance takes
  const ANG=[0,45,90,135,180,225,270,315];     // wipe directions (degrees, CSS gradient angles)
  document.querySelectorAll('.hm').forEach(link=>{
    const style=(link.className.match(/hm-(iris|cut|wipe)/)||[])[1]||'iris';
    const cover=link.querySelector('.hm-cover');
    const pill=link.querySelector('.hm-cursor');
    const urls=(link.dataset.montage||'').split(',').filter(Boolean);
    let frames=null,i=-1,z=2,timer=null,first=null,leave=null;
    const pt={x:0,y:0};                          // pointer position inside the image, for the iris
    let lastAng=-1;

    // The row image stays underneath. Montage frames (fetched on the first hover) play on
    // top of it; the last frame is a copy of the row image so the loop comes back round.
    function build(){
      frames=urls.concat([cover.currentSrc||cover.src]).map(u=>{const im=new Image();im.src=u;im.alt='';
        im.className='hm-frame';im.decoding='async';link.insertBefore(im,pill);return im;});
    }
    function show(n){
      i=n;const el=frames[i];el.style.zIndex=++z;
      el.classList.remove('on');void el.offsetWidth;el.classList.add('on');   // restart its motion
      if(el._a)el._a.cancel();
      if(style==='iris'){                       // soft circle grows from the pointer and fades up as it opens
        const w=link.clientWidth,h=link.clientHeight,F=140,R=Math.hypot(Math.max(pt.x,w-pt.x),Math.max(pt.y,h-pt.y))+F+2;
        const m=`radial-gradient(circle at ${pt.x}px ${pt.y}px, #000 calc(var(--hm-r) - ${F}px), transparent var(--hm-r))`;
        el.style.webkitMaskImage=el.style.maskImage=m;
        el._a=el.animate([{'--hm-r':'0px',opacity:0,transform:'scale(1.04)'},{opacity:1,offset:.55},
                          {'--hm-r':R+'px',opacity:1,transform:'scale(1)'}],
                         {duration:DUR.iris,easing:'cubic-bezier(.45,0,.25,1)',fill:'forwards'});
      }else if(style==='wipe'){                  // soft-edged wipe from a new direction each time
        let k;do{k=Math.floor(Math.random()*ANG.length);}while(k===lastAng||(lastAng>=0&&Math.abs(ANG[k]-ANG[lastAng])===180));
        lastAng=k;
        const m=`linear-gradient(${ANG[k]}deg, #000 calc(var(--hm-p) - 30%), transparent var(--hm-p))`;
        el.style.webkitMaskImage=el.style.maskImage=m;
        el._a=el.animate([{'--hm-p':'0%',transform:'scale(1.08)'},{'--hm-p':'130%',transform:'scale(1)'}],
                         {duration:DUR.wipe,easing:'cubic-bezier(.55,0,.3,1)',fill:'forwards'});
      }
      setTimeout(()=>{if(frames[i]===el)frames.forEach(f=>{if(f!==el)f.classList.remove('on');});},DUR[style]+80);   // only after the new one fully covers
    }
    function start(){
      if(!frames)build();
      clearTimeout(leave);link.classList.remove('hm-leaving');
      clearInterval(timer);clearTimeout(first);
      first=setTimeout(()=>{show(0);timer=setInterval(()=>show((i+1)%frames.length),STEP[style]);},180);
    }
    function stop(){
      clearInterval(timer);clearTimeout(first);timer=null;
      if(!frames)return;
      link.classList.add('hm-leaving');           // fade whatever is showing back to the row image
      leave=setTimeout(()=>{link.classList.remove('hm-leaving');frames.forEach(f=>{f.classList.remove('on');f.style.zIndex='';});i=-1;z=2;},400);
    }

    if(canHover){
      link.classList.add('hm-live');
      let tx=0,ty=0,x=0,y=0,raf=0,inside=false;
      const loop=()=>{x+=(tx-x)*.28;y+=(ty-y)*.28;pill.style.transform=`translate(${x}px,${y}px) translate(-50%,-50%)`;
        raf=(inside||Math.abs(tx-x)+Math.abs(ty-y)>.5)?requestAnimationFrame(loop):0;};
      link.addEventListener('pointerenter',e=>{const r=link.getBoundingClientRect();tx=x=pt.x=e.clientX-r.left;ty=y=pt.y=e.clientY-r.top;inside=true;
        link.classList.add('hm-hover');if(!raf)raf=requestAnimationFrame(loop);if(!reduce)start();});
      link.addEventListener('pointermove',e=>{const r=link.getBoundingClientRect();tx=pt.x=e.clientX-r.left;ty=pt.y=e.clientY-r.top;if(!raf)raf=requestAnimationFrame(loop);});
      link.addEventListener('pointerleave',()=>{inside=false;link.classList.remove('hm-hover');stop();});
    }
  });
})();
