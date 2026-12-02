/* Homepage case-study rows (Max 2026-11-30, Figma 152:930).
   Each row shows one image. While the mouse is over it, a montage of that project's
   images plays, and the cursor becomes the "Open" pill. Moving off returns to the
   first image. Three motion styles to choose from, set by a class on the link
   (12-01, session 18: iris / cut / wipe rejected as too cute; replaced by three quiet ones):
     .hm-settle   (Alex AI)       each image fades in while easing from 103% to 100%, then holds still
     .hm-dissolve (Fandom)        plain slow crossfade, long holds, no movement
     .hm-reveal   (Client Brands) a sharp edge slides left to right, always the same way; the image inside drifts a little the other way
   All three: one easing family, no randomness, first change about half a second into the hover.
   Touch screens and reduced motion: no montage, no custom cursor; the image is a link. */
(function(){
  const canHover=matchMedia('(hover:hover) and (pointer:fine)').matches;
  const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
  const STEP={settle:2800,dissolve:3700,reveal:2600};   // ms from one image to the next
  const DUR={settle:1400,dissolve:1200,reveal:1100};     // ms each image's entrance takes
  const DELAY=300;                                        // ms after hover before the first image starts
  document.querySelectorAll('.hm').forEach(link=>{
    const style=(link.className.match(/hm-(settle|dissolve|reveal)/)||[])[1]||'settle';
    const cover=link.querySelector('.hm-cover');
    const pill=link.querySelector('.hm-cursor');
    const urls=(link.dataset.montage||'').split(',').filter(Boolean);
    let frames=null,i=-1,z=2,timer=null,first=null,leave=null;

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
      if(style==='settle'){
        el._a=el.animate([{opacity:0,transform:'scale(1.03)'},{opacity:1,transform:'scale(1)'}],
                         {duration:DUR.settle,easing:'cubic-bezier(.33,0,.2,1)',fill:'forwards'});
      }else if(style==='dissolve'){
        el._a=el.animate([{opacity:0},{opacity:1}],
                         {duration:DUR.dissolve,easing:'cubic-bezier(.45,0,.55,1)',fill:'forwards'});
      }else{                                     // reveal: edge moves right, image drifts 24px left
        el._a=el.animate([{clipPath:'inset(0 100% 0 0)',transform:'translateX(24px)'},{clipPath:'inset(0 0 0 0)',transform:'translateX(0)'}],
                         {duration:DUR.reveal,easing:'cubic-bezier(.65,0,.35,1)',fill:'forwards'});
      }
      setTimeout(()=>{if(frames[i]===el)frames.forEach(f=>{if(f!==el){f.classList.remove('on');if(f._a){f._a.cancel();f._a=null;}}});},DUR[style]+80);   // only after the new one fully covers
    }
    function start(){
      if(!frames)build();
      clearTimeout(leave);link.classList.remove('hm-leaving');
      clearInterval(timer);clearTimeout(first);
      first=setTimeout(()=>{show(0);timer=setInterval(()=>show((i+1)%frames.length),STEP[style]);},DELAY);
    }
    function stop(){
      clearInterval(timer);clearTimeout(first);timer=null;
      if(!frames)return;
      link.classList.add('hm-leaving');           // fade whatever is showing back to the row image
      leave=setTimeout(()=>{link.classList.remove('hm-leaving');frames.forEach(f=>{f.classList.remove('on');f.style.zIndex='';if(f._a){f._a.cancel();f._a=null;}});i=-1;z=2;},400);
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
