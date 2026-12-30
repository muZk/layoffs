"""Rebuild bridge, coverage and metrics from files in this repository."""
import json,csv,glob,collections,datetime,re
from pathlib import Path
D=Path(__file__).resolve().parent;ROOT=D.parents[1]
V1={r['record_id']:r for r in json.loads((ROOT/'data/editions/v1-2026-12-23/2026-categorized.json').read_text())}
V2={r['record_id']:r for r in json.loads((ROOT/'data/editions/v2-2026-12-25/2026-categorized.json').read_text())}
KEY=json.loads((D/'blind/key_to_record_source.json').read_text());BL={}
for f in glob.glob(str(D/'blind/first/*.jsonl')):
 for l in open(f):x=json.loads(l);BL[x['key']]=x
LOG={x['record_id']:x for x in json.loads((D/'log.json').read_text())}
yes=lambda r:r['record_type']=='announcement' and 'exclusion' not in r
half=lambda r:'H1' if r['date']<'2026-07' else 'H2'
old_tracker=lambda d:'layoffs.fyi/ai-layoffs' in (d['source_url'] or '')
def codes(r,tracker=True):return {c for c,d in r['cause_details'].items() if tracker or not(d['attribution']=='tracker_only' or old_tracker(d))}
is_ai=lambda s:any(c.startswith('ai_') for c in s)
# bridge
B=collections.OrderedDict((k,[]) for k in('entries','exits','date_moves_between_halves','label_changes','headcount_changes','overlap_changes','controls'))
why=lambda k,f:next((x['reason'] for x in LOG[k]['fields'] if x['field']==f),None)
rows=[]
for k,a in V1.items():
 b=V2[k];base={'record_id':k,'company':b['company'],'date_v1':a['date'],'date_v2':b['date']}
 if yes(b) and not yes(a):B['entries'].append({**base,'excluded_before':(a.get('exclusion') or {}).get('reason',a['record_type']),'reason':why(k,'counted')})
 if yes(a) and not yes(b):B['exits'].append({**base,'exclusion':b['exclusion']['reason'],'counted_in':b['exclusion'].get('counted_in'),'laid_off_v1':a['laid_off'],'reason':why(k,'counted')})
 if half(a)!=half(b):B['date_moves_between_halves'].append({**base,'counted_v2':yes(b),'reason':why(k,'date')})
 ca,cb=codes(a),codes(b)
 ta=any(old_tracker(d) for d in a['cause_details'].values());tb=any(d['attribution']=='tracker_only' for d in b['cause_details'].values())
 if ca!=cb:B['label_changes'].append({**base,'counted_v2':yes(b),'added':sorted(cb-ca),'removed':sorted(ca-cb),'ai_v1':is_ai(ca),'ai_v2':is_ai(cb),'ai_only_from_tracker_v1':ta and not is_ai(codes(a,False)),'ai_only_from_tracker_v2':tb})
 if a['laid_off']!=b['laid_off'] or a['pct']!=b['pct']:B['headcount_changes'].append({**base,'counted_v2':yes(b),'laid_off_v1':a['laid_off'],'laid_off_v2':b['laid_off'],'pct_v1':a['pct'],'pct_v2':b['pct'],'attribution_v2':b['headcount']['attribution'],'coverage_v2':b['headcount']['coverage'],'reason':why(k,'laid_off') or why(k,'pct')})
 xa,xb=(a.get('exclusion') or {}).get('counted_in'),(b.get('exclusion') or {}).get('counted_in')
 if xa!=xb:B['overlap_changes'].append({**base,'counted_in_v1':xa,'counted_in_v2':xb,'reason':why(k,'counted') or why(k,'counted_in')})
 rows.append({**base,'half_v1':half(a),'half_v2':half(b),'counted_v1':int(yes(a)),'counted_v2':int(yes(b)),'laid_off_v1':a['laid_off'],'laid_off_v2':b['laid_off'],'pct_v1':a['pct'],'pct_v2':b['pct'],'reasons_v1':';'.join(sorted(ca)),'reasons_v2':';'.join(sorted(cb)),'ai_v1':int(is_ai(ca)),'ai_v2':int(is_ai(cb)),'ai_v2_without_tracker_only':int(is_ai(codes(b,False))),'counted_in_v2':xb,'closure_v2':b['review']['closure'],'fields_adjudicated':sum(1 for f in LOG[k]['fields'] if f['prevailed']!='snapshot')})
for k,note in(('layoff-2026-197','Verily: separate round'),('layoff-2026-210','Credit Karma: share of the Intuit plan'),('layoff-2026-155','Intuit')):
 B['controls'].append({'record_id':k,'control':note,'counted_v1':yes(V1[k]),'counted_v2':yes(V2[k]),'counted_in_v1':(V1[k].get('exclusion') or {}).get('counted_in'),'counted_in_v2':(V2[k].get('exclusion') or {}).get('counted_in')})
(D/'bridge_v1_v2.json').write_text(json.dumps(B,ensure_ascii=False,indent=1)+'\n')
with (D/'bridge_v1_v2.csv').open('w',newline='') as f:w=csv.DictWriter(f,list(rows[0]));w.writeheader();w.writerows(rows)
# coverage before / after, all 491 records
def pct(a,b):return f'{a}/{b} ({100*a/b:.0f}%)' if b else '0/0'
def cover(V,new):
 out={}
 for h in('H1','H2'):
  R=[r for r in V.values() if half(r)==h];n=len(R);Q=[r for r in R if yes(r)];rs=[d for r in R for d in r['cause_details'].values()];src=[d for d in rs if d['attribution']!='tracker_only' and not old_tracker(d)]
  o=collections.OrderedDict()
  o['records']=n;o['counted announcements']=len(Q)
  o['three fixed searches logged']=pct(sum(len({s['id'] for s in r['review'].get('searches',[])}&{'S1','S2','S3'})==3 for r in R),n)
  o['two or more sources listed']=pct(sum(len(set(r['review']['sources']))>=2 for r in R),n)
  o['sources tried per record, mean']=round(sum(len(r['review'].get('sources_consulted',[])) for r in R)/n,2) if new else 'not logged'
  o['limits stated']=pct(sum(bool(r['review'].get('limits')) for r in R),n) if new else 'not logged'
  for s in('complete','partial','insufficient'):o['closure '+s]=pct(sum(r['review'].get('closure')==s for r in R),n) if new else 'not defined'
  for s in('source_reviewed','partial','unavailable'):o['review status '+s]=pct(sum(r['review']['status']==s for r in R),n)
  for s in('read','quoted_by_press','blocked','not_found'):o['primary source '+s]=pct(sum(r['review'].get('primary_source')==s for r in R),n) if new else 'not logged'
  o['independent report read']=pct(sum(r['review'].get('independent_source')=='found_read' for r in R),n) if new else 'not logged'
  o['sourced reasons with quotation']=pct(sum(bool(d.get('quote')) for d in src),len(src))
  o['sourced reasons with publication date']=pct(sum(bool(d.get('published')) for d in src),len(src))
  for a in('company_stated','press_reported','worker_reported','reported_inference'):o['reasons '+a]=pct(sum(d['attribution']==a for d in src),len(src))
  o['reasons only from tracker']=pct(len(rs)-len(src),len(rs))
  if new:
   for b in('page_read','page_partial','search_text_only'):o['evidence '+b]=pct(sum(d['evidence_basis']==b for d in src),len(src))
  o['counted: with a figure']=pct(sum(r['laid_off'] is not None for r in Q),len(Q));o['counted: figure or percentage']=pct(sum(r['laid_off'] is not None or r['pct'] is not None for r in Q),len(Q))
  if new:
   for a in('company_stated','official_notice','press_reported','worker_reported','tracker_only'):o['figure attributed '+a]=pct(sum(r['laid_off'] is not None and r['headcount']['attribution']==a for r in Q),sum(r['laid_off'] is not None for r in Q))
  o['counted: with a sourced reason']=pct(sum(bool(codes(r,False)) for r in Q),len(Q))
  o['counted: functions identified']=pct(sum((r.get('affected_work') or {}).get('status')=='identified' for r in Q),len(Q))
  o['records with a denial']=pct(sum(bool(r['denials']) for r in R),n)
  o['industry known']=pct(sum(r['industry'] not in(None,'','Unknown') for r in R),n);o['country known']=pct(sum(r['country'] not in(None,'','Unknown') for r in R),n)
  if new:o['records with unresolved items']=pct(sum('unresolved' in r for r in R),n);o['adjudicated records']=pct(sum(r['review']['adjudicated'] for r in R),n)
  out[h]=o
 return out
c1,c2=cover(V1,False),cover(V2,True);keys=list(c2['H1'])
with (D/'coverage_before_after.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['measure','H1 before','H2 before','H1 after','H2 after'])
 for k in keys:w.writerow([k,*(c.get(k,'not logged') for c in(c1['H1'],c1['H2'],c2['H1'],c2['H2']))])
# metrics
def share(R,f):
 R=list(R);a=sum(map(bool,map(f,R)));return {'ai':a,'announcements':len(R),'share':round(a/len(R),4) if R else None}
def split(V,f,sel=yes):
 q=lambda r:'Q'+str((int(r['date'][5:7])+2)//3);A=[r for r in V if sel(r)]
 return {'year':share(A,f),'H1':share([r for r in A if half(r)=='H1'],f),'H2':share([r for r in A if half(r)=='H2'],f),**{z:share([r for r in A if q(r)==z],f) for z in('Q1','Q2','Q3','Q4')}}
def within(r,days):
 t=datetime.date.fromisoformat(r['date'])
 return any(c.startswith('ai_') and d['published'] and (datetime.date.fromisoformat(d['published'][:10])-t).days<=days for c,d in r['cause_details'].items() if d['attribution']!='tracker_only')
def not_accumulated(r):
 drop={f['field'][7:] for f in LOG[r['record_id']]['fields'] if f['field'].startswith('reason:') and f['decided_by_accumulated_link'] and f['final']=='recorded'}
 return is_ai(codes(r,False)-drop)
blind=[{'date':b['event']['date'],'counted':b['event']['decision']=='include' and (V1[k].get('exclusion') or {}).get('reason')!='not_in_tracker','ai':any(x['code'].startswith('ai_') for x in b['reasons']),'company':any(x['code'].startswith('ai_') and x['attribution']=='company_stated' for x in b['reasons'])} for k,z in KEY.items() for b in[BL[z]]]
M={'definition':'Share of counted announcements with at least one AI reason. Several reasons can apply.','version_1':split(V1.values(),lambda r:is_ai(codes(r))),'version_1_without_tracker_labels':split(V1.values(),lambda r:is_ai(codes(r,False))),
 'version_2':split(V2.values(),lambda r:is_ai(codes(r))),'version_2_without_tracker_only':split(V2.values(),lambda r:is_ai(codes(r,False))),
 'version_2_company_stated':split(V2.values(),lambda r:any(c.startswith('ai_') and d['attribution']=='company_stated' for c,d in r['cause_details'].items())),
 'version_2_ai_substitution':split(V2.values(),lambda r:'ai_substitution' in r['causes']),
 'version_2_evidence_published_within_30_days':split(V2.values(),lambda r:within(r,30)),
 'version_2_without_reasons_decided_by_accumulated_links':split(V2.values(),not_accumulated),
 'version_2_complete_closure_only':split(V2.values(),lambda r:is_ai(codes(r)),lambda r:yes(r) and r['review']['closure']=='complete'),
 'version_2_events_at_least_30_days_old_at_review':split(V2.values(),lambda r:is_ai(codes(r)),lambda r:yes(r) and r['review']['days_from_event_to_review']>=30),
 'blind_first_coding_only':split(blind,lambda r:r['ai'],lambda r:r['counted'] and r['date']>='2026'),'blind_first_coding_company_stated':split(blind,lambda r:r['company'],lambda r:r['counted'] and r['date']>='2026')}
Y=[r for r in V2.values() if yes(r)]
M['people']={v:{h:{'sum_of_known_figures':sum(r['laid_off'] or 0 for r in V.values() if yes(r) and half(r)==h),'with_figure':sum(r['laid_off'] is not None for r in V.values() if yes(r) and half(r)==h),'without_figure':sum(r['laid_off'] is None for r in V.values() if yes(r) and half(r)==h)} for h in('H1','H2')} for v,V in(('version_1',V1),('version_2',V2))}
M['reasons_version_2']={h:dict(collections.Counter(c for r in Y if half(r)==h for c in r['causes']).most_common()) for h in('H1','H2')}
M['recent_tail']=[{'month':f'2026-{m:02d}','announcements':len(R),'days_to_review_min':min(r['review']['days_from_event_to_review'] for r in R),'days_to_review_max':max(r['review']['days_from_event_to_review'] for r in R),'complete':sum(r['review']['closure']=='complete' for r in R),'with_figure':sum(r['laid_off'] is not None for r in R),'with_sourced_reason':sum(bool(codes(r,False)) for r in R)} for m in range(1,13) for R in[[r for r in Y if r['date'][5:7]==f'{m:02d}']]]
W={h:collections.Counter(f['prevailed'] for x in LOG.values() if x['half']==h for f in x['fields'] if f['prevailed'] not in('snapshot','n/a')) for h in('H1','H2')}
M['adjudication']={h:{'decisions':sum(W[h].values()),**W[h],'decided_by_accumulated_link':sum(f['decided_by_accumulated_link'] for x in LOG.values() if x['half']==h for f in x['fields'])} for h in W}
M['large_without_ai_reason']=[{'record_id':r['record_id'],'company':r['company'],'date':r['date'],'laid_off':r['laid_off'],'reasons':r['causes'],'closure':r['review']['closure'],'primary_source':r['review']['primary_source']} for r in sorted(Y,key=lambda r:-(r['laid_off'] or 0)) if (r['laid_off'] or 0)>=1000 and not is_ai(codes(r))]
M['capped_or_range_figures']=[{'record_id':r['record_id'],'company':r['company'],'date':r['date'],'laid_off_v1':V1[r['record_id']]['laid_off'],'alternatives':r['headcount']['alternatives']} for r in Y if r['laid_off'] is None and V1[r['record_id']]['laid_off'] is not None]
(D/'metrics.json').write_text(json.dumps(M,ensure_ascii=False,indent=1)+'\n')
if __name__=='__main__':
 for k,v in M.items():
  if isinstance(v,dict) and 'year' in v:print(f'{k:58}',*(f"{h} {v[h]['ai']}/{v[h]['announcements']}={v[h]['share']}" for h in('year','H1','H2')))
 print(json.dumps(M['people']),json.dumps(M['adjudication']));print({k:len(v) for k,v in B.items()},B['controls'])
 print(M['large_without_ai_reason']);print([(x['company'],x['laid_off_v1']) for x in M['capped_or_range_figures']]);print(*M['recent_tail'],sep='\n')
