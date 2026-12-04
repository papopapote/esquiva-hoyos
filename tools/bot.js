// Bot de prueba (solo para tests locales): juega todos los niveles de la comuna y escribe el resultado en <pre id="bot">.
// Uso: tools/run_bot.sh <slug>   (copia temporal de index.html con este script; Chrome headless + --dump-dom)
(function(){
  const EH = window.EH, out = [], key = (code, down) => dispatchEvent(new KeyboardEvent(down ? 'keydown' : 'keyup', { code }));
  let li = 0, steps = 0, braking = false;
  function start(){ EH.goLevels(); EH.startLevel(li); steps = 0; }
  function tick(){
    for (let n = 0; n < 400; n++){
      const G = EH.G;
      if (G.state === 'done' || steps > 60 * 900){
        out.push(`nivel ${li + 1} ${G.L.name}: ${G.ok ? 'OK' : 'FALLA'} t=${Math.round(G.t || 0)}s pen=${G.pen} hoyos=${G.hits} km=${(G.L.best / 1000).toFixed(1)}${G.obra ? " obra" : ""}${G.ok ? '' : ' (' + (G.why || 'tiempo de prueba agotado; a ' + Math.round(Math.hypot(G.goal.x - G.P.x, G.goal.y - G.P.y)) + ' m de la meta, gps ' + G.gps.length + ', calle ' + EH.ED[G.P.e].name + ', v ' + G.P.v.toFixed(1)) + ')'}`);
        if (braking){ key('Space', false); braking = false; }
        li++; if (li >= Math.min(window.MAIPU.levels.length, +(new URLSearchParams(location.search).get('n') || 99))){ done(); return; } start(); break;
      }
      if (G.meter !== undefined && G.state === 'run') G.meter = Math.max(G.meter, 60);   // prueba de recorrido: la carga no se agota
      if (G.comic) G.comic.t = Math.max(G.comic.t, (G.comic.end || 0));
      const P = G.P;
      if (P && G.state === 'run'){
        // esquivar: elige la posición lateral más despejada (hoyos del arco + autos) en los próximos 40 m
        const e = EH.ED[P.e], l0 = P.dir > 0 ? e.lo + 1.2 : -e.hi + 1.2, l1 = P.dir > 0 ? e.hi - 1.2 : -e.lo - 1.2;
        const obs = [];
        for (const h of (EH.hz(P.e) || [])){ if (h.gone || h.t === 'pintura') continue; const ds = (h.s - P.s) * P.dir; if (ds > -2 && ds < 40) obs.push({ ds, lat:h.off * P.dir, r:(h.r || 1) * 0.6 + 1.6 + (h.t === 'puesto' ? 1.2 : 0) }); }
        const hx = Math.cos(P.ang), hy = Math.sin(P.ang);
        for (const c of (G.cars || [])){ if (c.dead) continue; const rx = c.x - P.vx, ry = c.y - P.vy, al = rx * hx + ry * hy, sd = rx * -hy + ry * hx; if (al > -3 && al < 40) obs.push({ ds:al, lat:P.lat + sd, r:2.6 }); }
        let best = P.tgtLat, bc = 1e9, danger = false;
        for (let L = l0; L <= l1 + 1e-6; L += 0.4){
          let cost = Math.abs(L - P.lat) * 0.4;
          for (const o of obs){ const gap = Math.abs(L - o.lat); if (gap < o.r) cost += (o.r - gap) * 30 / (1 + Math.max(0, o.ds) / 12); }
          if (cost < bc){ bc = cost; best = L; }
        }
        for (const o of obs) if (o.ds < 14 && Math.abs(P.lat - o.lat) < o.r) danger = true;
        P.tgtLat = best;
        const ina = G.inaug && (G.inaug.state === 'speech' || (G.inaug.state === 'wait' && G.inaug.d < 45 && P.v > 6));
        const slow = ina || (danger && P.v > 15);
        if (slow !== braking){ key('Space', slow); braking = slow; }
      }
      EH.update(1 / 60); steps++;
    }
    setTimeout(tick, 0);
  }
  function done(){ const pre = document.createElement('pre'); pre.id = 'bot'; pre.textContent = 'BOT ' + window.COMUNA + '\n' + out.join('\n') + (window.GLOB ? '' : '') + (typeof GLOB !== 'undefined' && new URLSearchParams(location.search).get('glob') ? '\nGLOB churus=' + GLOB.churus + ' logros=' + Object.keys(GLOB.logros).join(',') + ' comunas=' + JSON.stringify(GLOB.comunas) : ''); document.body.appendChild(pre); }
  addEventListener('error', e => { out.push('ERROR JS: ' + e.message + ' @' + e.lineno); done(); });
  setTimeout(() => { try { start(); tick(); } catch(e){ out.push('ERROR: ' + e.message); done(); } }, 300);
})();
