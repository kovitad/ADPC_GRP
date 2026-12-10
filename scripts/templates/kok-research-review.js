// Evidence is injected offline from the actual run; never fetch new forcing or launch a model here.
(() => {
  'use strict';
  const r = data.review;
  if (!r) return;
  const text = (id, value) => { document.getElementById(id).textContent = String(value); };
  const number = (value, digits = 2) => Number(value).toLocaleString('en-GB', {
    maximumFractionDigits:digits
  });
  const utc = value => new Date(value).toISOString().replace('T',' ').replace('Z',' UTC');
  const fact = (target, label, value) => {
    const dt = document.createElement('dt');
    const dd = document.createElement('dd');
    dt.textContent = label;
    dd.textContent = String(value);
    document.getElementById(target).append(dt,dd);
  };
  const configNumber = key => {
    const line = r.configuration.split('\n').find(line => line.startsWith(key+'='));
    return line ? line.slice(key.length+1) : 'Not recorded';
  };
  const facts = [
    ['Displayed case',data.case],
    ['Run state','Completed numerical experiment; scientifically unvalidated; no operational use'],
    ['Executed (UTC)',utc(r.started_at)+' → '+utc(r.finished_at)],
    ['Elapsed wall time',number(r.wall_seconds)+' s (includes container overhead)'],
    ['Process checks','Exit '+r.exit_code+'; OOM killed: '+r.oom_killed],
    ['Native grid',r.grid.size.join(' × ')+' cells; '+data.cell+' m; '+r.grid.crs],
    ['Simulation duration',number(r.duration_seconds/3600)+' hours; saved every '+
      number(r.snapshot_interval_seconds/60)+' minutes; '+data.frames.length+' depth frames'],
    ['Uniform Manning n',configNumber('const_mann')+' (hypothetical, not calibrated)'],
    ['Candidate model reach',r.source.unreviewed_reach_id+' (identity / suitability unreviewed)'],
    ['Assumed source location',r.source.lat.toFixed(6)+'°N, '+r.source.lon.toFixed(6)+'°E; interior cell'],
    ['Saved forcing origin',utc(r.forcing.saved_start)+'; modelled median, not observed flow'],
    ['Final saved-frame result',number(data.stats.at(-1).maximum_saved_depth_m,3)+
      ' m max; '+number(data.stats.at(-1).area_at_least_0_1m_km2,4)+
      ' km² ≥0.1 m (scenario outputs, not expected flooding)']
  ];
  facts.forEach(([key,value])=>fact('review-facts',key,value));
  r.forcing.values_hours_m3s.forEach(([hour,flow])=>{
    const row=document.createElement('tr');
    const valid=new Date(new Date(r.forcing.saved_start).getTime()+hour*3600000).toISOString();
    [number(hour),utc(valid),number(flow,3),hour>r.duration_seconds/3600 ?
      'Interpolation lookahead; not simulated to this time' : 'Scenario forcing'].forEach(value=>{
      const cell=document.createElement('td');cell.textContent=value;row.append(cell);
    });
    document.getElementById('review-forcing').append(row);
  });
  const width=r.grid.size[0]*r.grid.cell_size_m;
  const height=r.grid.size[1]*r.grid.cell_size_m;
  text('review-domain-width',number(width/1000)+' km east–west');
  text('review-domain-height',number(height/1000)+' km north–south; UTM grid shown conceptually');
  const t=r.grid.transform;
  const x=220+(r.source.x-t[0])/width*500;
  const y=65+(t[3]-r.source.y)/height*397.14;
  const dot=document.getElementById('review-source-dot');
  dot.setAttribute('cx',x);dot.setAttribute('cy',y);
  const arrow=document.getElementById('review-source-arrow');
  arrow.setAttribute('y1',y);arrow.setAttribute('y2',y);arrow.setAttribute('x2',x-12);
  document.getElementById('review-source-label').setAttribute('y',y-22);
  text('review-domain-caption','Single-cell inflow at '+r.source.lat.toFixed(6)+'°N, '+
    r.source.lon.toFixed(6)+'°E. Rectangle is the test grid, not a reviewed watershed. '+
    'All edges are simplified open boundaries; no river cross-section was surveyed for this case.');
  text('review-volume','Nominal six-hour injected volume: '+
    number(r.nominal_injected_volume_m3)+' m³. Final retained minus nominal: '+
    number(r.retained_minus_nominal_m3)+' m³. This is a numerical consistency check, '+
    'not full water-balance or observed-flood validation.');
  const url=new URL('https://geoglows.ecmwf.int/api/v2/forecaststats/'+
    encodeURIComponent(r.source.unreviewed_reach_id));
  url.searchParams.set('format','json');
  url.searchParams.set('date',r.forcing.saved_start.slice(0,10).replaceAll('-',''));
  const link=document.getElementById('review-dated-api');
  link.href=url.href;link.textContent='GET '+url.href;
  text('review-curl',"curl '"+url.href+"'");
  text('review-config',r.configuration);
  [['Pinned image',r.image],['Inspected source revision',r.image_source_commit],
   ['Scenario prepared',utc(r.prepared_at)],['Solver log SHA-256',r.solver_log_sha256],
   ['Local implementation status','Uncommitted research scripts; hashes identify this local build']]
    .forEach(([key,value])=>fact('review-audit-facts',key,value));
  for (const [group,files] of [['Input',r.input_hashes],['Raw solver depth',r.depth_hashes],
    ['Local code',r.code_hashes]]) {
    files.forEach(item=>{
      const row=document.createElement('tr');
      [group+': '+item.file,item.sha256].forEach(value=>{
        const cell=document.createElement('td');cell.textContent=value;row.append(cell);
      });
      document.getElementById('review-hashes').append(row);
    });
  }
  document.getElementById('print-review').addEventListener('click',()=>window.print());
  let openBeforePrint=[];
  window.addEventListener('beforeprint',()=>{
    openBeforePrint=[...document.querySelectorAll('#review details')].map(node=>[node,node.open]);
    openBeforePrint.forEach(([node])=>{node.open=true;});
  });
  window.addEventListener('afterprint',()=>{
    openBeforePrint.forEach(([node,wasOpen])=>{node.open=wasOpen;});
  });
})();
