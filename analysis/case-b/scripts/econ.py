import duckdb
con=duckdb.connect('/tmp/claude-0/-home-claude/d6816e91-a4c9-5f3d-8210-80e74e51654e/scratchpad/dfs.duckdb', read_only=True)
q="""select case when reftype<>'no_ref' then reftype when chan='creator_partner' then 'creator_nonref' else 'paid_nonref' end sg,
 count(*) apps, sum(approved::int) appr, sum(acct::int) funded, sum(case when approved then w else 0 end) fa, sum(case when acct then w else 0 end) ff, sum(case when auto_out='review' then 1 else 0 end) rev
 from segw where nmb and dt between '2026-07-01' and '2026-09-15' group by 1"""
spend=dict(con.execute("""select case when ch.channel_code='creator_partner' then 'creator' else 'paid' end, sum(spend_usd) from media_spend_daily m join channels ch using(channel_id) where campaign_id='NMB_2026' and spend_date<='2026-09-15' group by 1""").fetchall())
print(spend)
for sg,apps,appr,funded,fa,ff,rev in con.execute(q).fetchall():
    media = spend['paid'] if sg=='paid_nonref' else 0
    if sg=='creator_nonref': media=spend['creator']*0.9
    if sg=='ref_double': media=spend['creator']*0.1
    reward = {'ref_standard':50,'ref_double':100}.get(sg,0)*funded*0.9
    bonus=200*0.9*funded; kyc=15.75*apps; review=48*rev; onb=35*funded
    for conv,frc in [('approved',fa),('funded',ff)]:
        fraud=1200*frc; total=media+bonus+reward+kyc+review+onb+fraud
        good=funded-ff
        print(f"{sg:15s} conv={conv:8s} apps={apps:6d} funded={funded:5d} fraud_rate_appr={fa/appr:.3f} media=${media/1e3:.0f}K bonus=${bonus/1e3:.0f}K reward=${reward/1e3:.0f}K fraud=${fraud/1e3:.0f}K total=${total/1e3:.0f}K cost/good_funded=${total/good:.0f} paidCPA=${media/funded if media else 0:.0f}")
