import duckdb
con=duckdb.connect('/tmp/claude-0/-home-claude/d6816e91-a4c9-5f3d-8210-80e74e51654e/scratchpad/dfs.duckdb', read_only=True)
rows=con.execute("""select f.score, f.code_seq, f.dde, coalesce(r.route,'') route, f.w, f.c1, f.auto_out, f.nmb, f.reftype
 from fl f left join rte r using(application_id) where f.dt between '2026-07-01' and '2026-08-31'""").fetchall()
days=62
import os
LOSS=float(os.environ.get('LOSS',1200)); REV=48; GOOD_LOST=float(os.environ.get('GL',50)); FM=os.environ.get('FM','1'); FM=FM if FM=='obs' else float(FM)
CATCH={'MR':0.83,'IV':0.22}; ABAND={'MR':0.106,'IV':0.222}
def run(name, assign):
    out=dict(rev=0,iv=0,fraud_appr=0,fraud_caught=0,good_rev=0,good_lost=0,cost=0,decl=0)
    for s,cs,dd,route,w,c1,ao,nmb,rt in rows:
        a=assign(s,cs,dd,route)
        p=(w*FM if FM!='obs' else c1)
        if a=='D':
            out['decl']+=1
            if not (s>=0.84): out['fraud_caught']+=p; out['good_lost']+=(1-p); out['good_decl']=out.get('good_decl',0)+(1-p)
            continue
        if a=='A': out['fraud_appr']+=p; continue
        k=a; out['rev']+=1
        if k=='IV': out['iv']+=1
        out['fraud_caught']+=p*CATCH[k]; out['fraud_appr']+=p*(1-CATCH[k])
        out['good_rev']+=(1-p); out['good_lost']+=(1-p)*ABAND[k]
    m=30/days
    cost=(out['fraud_appr']*LOSS+out['rev']*REV+out['good_lost']*GOOD_LOST)*m
    print(f"{name:12s} rev/day={out['rev']/days:6.0f} (IV {out['iv']/days:4.0f})  fraud_appr/30d={out['fraud_appr']*m:6.0f} caught/30d={out['fraud_caught']*m:5.0f} good_in_review/30d={out['good_rev']*m:6.0f} good_lost/30d={out['good_lost']*m:5.0f} cost/30d=${cost/1e6:5.2f}M  [fraud ${out['fraud_appr']*m*LOSS/1e6:.2f}M review ${out['rev']*m*REV/1e6:.2f}M lost ${out['good_lost']*m*GOOD_LOST/1e6:.3f}M] good_decl/30d={out.get('good_decl',0)*m:.0f}")
    return out
flag=lambda cs,dd: cs>5 or dd>=4
def cur(s,cs,dd,route):
    if route=='routed_to_identity_verification': return 'IV'
    if s>=0.84: return 'D'
    if s>=0.52: return 'MR'
    return 'A'
def rec(s,cs,dd,route):
    if s>=0.84: return 'D'
    if s>=0.45 or flag(cs,dd): return 'MR'
    return 'A'
def rec_keepiv(s,cs,dd,route):
    if route=='routed_to_identity_verification' and not flag(cs,dd) and s<0.45: return 'IV'
    return rec(s,cs,dd,route)
def strict(s,cs,dd,route):
    if s>=0.84: return 'D'
    if s>=0.30 or flag(cs,dd): return 'MR'
    if route=='routed_to_identity_verification': return 'IV'
    return 'A'
def noiv(s,cs,dd,route):
    if s>=0.84: return 'D'
    if s>=0.52: return 'MR'
    return 'A'
def flag_decl(s,cs,dd,route):
    if s>=0.84 or (cs>10 and dd>=4): return 'D'
    if s>=0.45 or flag(cs,dd): return 'MR'
    return 'A'
import sys
for n,f in [('current',cur),('drop_IV',noiv),('recommend',rec),('rec+keepIV',rec_keepiv),('stricter',strict),('rec+decl',flag_decl)]: run(n,f)
