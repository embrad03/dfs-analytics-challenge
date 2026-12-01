import duckdb, sys, glob, os
D='/tmp/claude-0/-home-claude/d6816e91-a4c9-5f3d-8210-80e74e51654e/scratchpad/data'
DB='/tmp/claude-0/-home-claude/d6816e91-a4c9-5f3d-8210-80e74e51654e/scratchpad/dfs.duckdb'
new = not os.path.exists(DB)
con = duckdb.connect(DB)
if new:
    for f in sorted(glob.glob(D+'/*.csv')):
        t = os.path.basename(f).rsplit('_',1)[0]
        con.execute(f"create table {t} as select * from read_csv_auto('{f}', header=true, sample_size=-1)")
sql = sys.stdin.read()
for stmt in [s for s in sql.split(';') if s.strip()]:
    r = con.execute(stmt)
    try:
        cols=[d[0] for d in r.description]; rows=r.fetchall()
        print(' | '.join(cols))
        for row in rows: print(' | '.join('' if v is None else (f'{v:.4g}' if isinstance(v,float) else str(v)) for v in row))
        print('---')
    except Exception as e: pass
