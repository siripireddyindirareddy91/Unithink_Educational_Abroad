from pathlib import Path
rules={
'career': '''
.stitch-career-top{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(340px,.85fr);gap:40px;max-width:1280px;margin:auto;padding:64px 32px;align-items:start}
.stitch-career-top .cc-hero,.stitch-career-top .cc-hero-grid{display:contents}.stitch-career-top .cc-book{grid-column:2;grid-row:1/span 2;padding:0;background:transparent}.stitch-career-top .cc-book-grid{display:block;padding:0;width:100%}
.cc-hero-copy{grid-column:1;grid-row:1}.cc-proof{grid-column:1;grid-row:2;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));padding:0;gap:12px}
.cc-proof li{background:#fff;border:1px solid #e7dfd8;padding:20px;border-radius:12px;list-style:none}
.cc-book-grid>div:first-child{grid-column:2;grid-row:1;padding:24px 24px 0;background:#fff;border-radius:16px 16px 0 0;border:1px solid #e7dfd8;border-bottom:0}
.cc-book-grid>.panel{box-shadow:none;margin-top:0;border-radius:0 0 16px 16px;padding:24px;border-top:0}
.cc-hero-copy h1{max-width:15ch;font-size:clamp(2.4rem,4.2vw,3.8rem)}.cc-book .callback{box-shadow:none;border:0;padding:0}.cc-proof li{box-shadow:none}.cc-hero-copy .lead{max-width:54ch}.cc-founder img{object-fit:cover;object-position:center top;filter:none;border-radius:16px}.price-grid{grid-template-columns:minmax(0,1.2fr) minmax(300px,.8fr);gap:48px;align-items:start}.pay{border-top:4px solid #A51217}
''',
'india': '''
.split-hero .split{display:block}.split-copy{position:static;inset:auto;width:100%;max-width:850px;margin:0 auto 40px;text-align:center}.split-copy h1{max-width:22ch;margin-inline:auto;font-size:clamp(2.25rem,4.2vw,3.75rem)}.split-copy>p{margin-inline:auto}.split-copy .crumb{justify-content:center}.split-copy .row{justify-content:center}
.split-map{width:100%;max-width:1200px;margin:auto}.ex{border:1px solid #e7dfd8;border-radius:20px;overflow:hidden;background:#fff;box-shadow:0 16px 40px #1b1a1909}
.ex-top{padding:20px 24px;background:#faf7f3;border-bottom:1px solid #e7dfd8}.ex-top button{background:#fff;border-color:#e2d8cf;color:#1e3a5f}.ex-filters{display:flex;flex-wrap:wrap;gap:10px;padding:16px 24px;border-bottom:1px solid #e7dfd8;background:#fff}.ex-filters select{max-width:100%;min-height:44px}.ex-body{display:grid;grid-template-columns:minmax(0,1.65fr) minmax(280px,.85fr);min-height:0;align-items:stretch}.ex-map{position:relative;height:560px;overflow:hidden;background:#faf7f3}.ex-svg{display:block;width:100%;height:100%;max-width:none}.ex-panel{height:560px;max-height:560px;overflow-y:auto;overscroll-behavior:contain;padding:24px;background:#fff;border-left:1px solid #e7dfd8;align-content:start}.ex-panel ul{padding:0;list-style:none}.ex-panel li{border-bottom:1px solid #eee7e1}.ex-panel button{min-height:44px;text-align:left}.ex-land circle{fill:#d8d4cc}.sm-band .grid{grid-template-columns:repeat(4,minmax(0,1fr))}
''',
'abroad': '''
.split{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px;align-items:center}.split-map{background:#fff;border:1px solid #e7dfd8;border-radius:20px;padding:12px}
#find{background:#f5f0e9;padding:64px 0}.m-form{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;background:#fff;padding:28px;border-radius:16px;border:1px solid #e7dfd8}.m-form fieldset{min-width:0;margin:0}
.m-out{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;padding:0}.m-out>li{list-style:none;background:#fff;border:1px solid #e7dfd8;border-radius:16px;padding:24px}
#compare-countries{padding-top:64px}#plan{padding-top:64px}.dmap-zone{padding:56px 0}.dmap{border-radius:20px;overflow:hidden;border:1px solid #e7dfd8}
''',
'research': '''
.rmh{display:block}.rmh-copy{max-width:900px;margin:0 auto;text-align:center}.rmh-copy .row{justify-content:center}
.rmh-pillars{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin:40px 0 0;padding:0}.rmh-pillars li{list-style:none;border:1px solid #e7dfd8;background:#fff;padding:24px;border-radius:16px;display:flex;flex-direction:column;gap:10px}
.rm-steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;padding:0}.rm-steps>li{list-style:none;background:#fff;border:1px solid #e7dfd8;border-radius:16px;padding:28px;position:relative}.rm-steps>li>span{display:inline-grid;place-items:center;width:40px;height:40px;background:#f8e9e9;color:#A51217;border-radius:10px;margin-bottom:16px}
.two{grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:32px}.rules{border-left:4px solid #A51217;background:#fff8f4;padding:28px;border-radius:12px}
''',
'pricing': '''
.jump{display:flex;justify-content:center;gap:12px;padding:24px;position:relative}.jump a{border:1px solid #e7dfd8;border-radius:100px;padding:12px 20px;background:#fff}
.journey{display:grid;grid-template-columns:240px minmax(0,1fr);gap:40px;padding-top:56px;padding-bottom:56px;border-top:1px solid #e7dfd8}.j-head{padding-top:24px}.plans{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}.plan{display:flex;flex-direction:column;background:#fff;border:1px solid #e7dfd8;border-radius:18px;padding:32px;box-shadow:0 8px 28px #1b1a1906}.plan.full{border-top:4px solid #A51217}.plan ul{flex:1}.plan .pr{font-size:28px;font-weight:800;line-height:1.3}.plan .btn{width:100%;text-align:center}.credit{max-width:1000px;margin:32px auto}
''',
'college': '''
.pred{display:grid;grid-template-columns:minmax(280px,360px) minmax(0,1fr);gap:32px;align-items:start;padding-top:40px;padding-bottom:64px}.controls{position:sticky;top:110px;padding:28px;border:1px solid #e7dfd8;border-radius:16px;background:#fff;box-shadow:0 12px 32px #1b1a1908}.results{min-width:0}.results .grid{grid-template-columns:1fr}.results article{padding:24px;border-left:4px solid #1E3A5F}.results h2{font-size:26px}
''',
'admit': '''
.pred{display:grid;grid-template-columns:minmax(300px,420px) minmax(0,1fr);gap:32px;align-items:start;padding-top:40px;padding-bottom:64px}.controls{position:sticky;top:110px;padding:28px;border:1px solid #e7dfd8;border-radius:16px;background:#fff}.controls label{display:block;margin-bottom:16px}.results{min-width:0}.results .grid{grid-template-columns:1fr}.results article{padding:28px;border-top:3px solid #1E3A5F}
''',
'cost': '''
.calc{display:grid;grid-template-columns:minmax(300px,.9fr) minmax(0,1.1fr);gap:28px;align-items:start;padding-top:40px;padding-bottom:64px}.controls{background:#fff;border:1px solid #e7dfd8;padding:28px;border-radius:16px}.result{background:#1E3A5F;color:#fff;padding:36px;border-radius:20px;min-width:0}.result h2,.result h3,.result p,.result .muted{color:inherit}.result a{color:#fff;text-decoration:underline}.result input,.result select{color:#1b1a19}.compare{grid-column:1/-1;background:#fff;padding:28px;border-radius:16px;border:1px solid #e7dfd8}
''',
'emi': '''
.emi{display:grid;grid-template-columns:minmax(300px,.9fr) minmax(0,1.1fr);gap:32px;align-items:start}.controls{background:#fff;border:1px solid #e7dfd8;padding:28px;border-radius:16px}.out{background:#fff;border:1px solid #e7dfd8;border-radius:20px;padding:32px;min-width:0;border-top:4px solid #A51217}#emi{font-size:clamp(36px,4vw,56px);font-weight:800;color:#A51217}.out .grid{gap:16px}.out table{font-variant-numeric:tabular-nums}
''',
'assessment': '''
.quiz{max-width:1040px}.progress{border:1px solid #e7dfd8;border-radius:14px;background:#fff;padding:20px;margin-bottom:24px}.qs{background:#fff;border:1px solid #e7dfd8;border-radius:20px;padding:32px}.qs .q{border:0;background:transparent;padding:16px 0}.qs .q legend{font-size:22px;line-height:1.5}.qs .q label{border:1px solid #e7dfd8;border-radius:10px;padding:16px}.results{border-radius:20px;padding:32px;background:#f5f0e9;margin-top:32px}
''',
'profile': '''
#start{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px 48px;align-items:start}#start>.hero,#start>.parts,#start>.more,#start>p{grid-column:1}#start>.gate,#start>.start-form{grid-column:2}#start>.gate{grid-row:1;background:#fff;border:1px solid #e7dfd8;border-radius:16px;padding:28px}#start>.start-form{grid-row:2/span 6;background:#fff;border:1px solid #e7dfd8;border-radius:16px;padding:28px}#start .hero{text-align:left;padding:0}#start .parts{display:grid;grid-template-columns:1fr 1fr;gap:12px;padding:0}#start .parts li{list-style:none;background:#f5f0e9;border-radius:12px;padding:20px}#quiz{max-width:900px;margin:auto}#quiz .q{background:#fff;border:1px solid #e7dfd8;border-radius:16px;padding:24px;margin-bottom:20px}.steps{flex-wrap:wrap}
''',
'evaluation': '''
.pe>.wrap.narrow{max-width:1160px;display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);gap:24px 56px;align-items:start}.stitch-evaluation-intro{grid-column:1;grid-row:1}.pe-form{grid-column:2;grid-row:1/span 2;background:#fff;border:1px solid #e7dfd8;border-radius:20px;padding:32px}.pe-faq{grid-column:1;grid-row:2}.pe-faq details{padding:18px;border-bottom:1px solid #e7dfd8}
''',
'happy': '''
.hp{max-width:1080px}.hp-form{background:#fff;border:1px solid #e7dfd8;border-radius:20px;padding:32px;max-width:850px;margin:auto}.hp-form fieldset{border:0;padding:0}.hp-form .q{padding:24px 0;border-bottom:1px solid #e7dfd8}.hp-form label{border-radius:10px;padding:14px}.hp-result{margin-top:32px;padding:36px;border-radius:20px;background:#f5f0e9}.hp-dreams{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}.hp-type{font-size:36px}
''',
'dream': '''
.dd-hero{text-align:center}.dd-picks{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:32px}.dd-picks>*{padding:24px 16px;border:1px solid #e7dfd8;border-radius:16px;background:#fff;min-height:90px;text-align:center}.dd-body .path{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;padding:0}.path li{list-style:none;padding:24px;background:#fff;border:1px solid #e7dfd8;border-top:3px solid #A51217;border-radius:12px}.life{background:#f5f0e9;border-radius:20px;padding:32px;margin:32px 0}.life .cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
''',
'parents': '''
.pc-hero .wrap{max-width:1000px;text-align:center}.pc-hero .row{justify-content:center}.grid{grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}.pc-soft .two{display:grid;grid-template-columns:1fr 1fr;gap:28px}.pc-card{padding:32px;border-radius:18px;background:#fff;border:1px solid #e7dfd8}.pc-ink{background:#1E3A5F;color:#fff}.pc-ink h2,.pc-ink h3{color:#fff}.pc-card li{padding:10px 0;line-height:1.7}.faq{max-width:960px}
''',
'guides': '''
.hero .wrap{max-width:1000px;text-align:center}.glist{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;padding:0}.glist>li{list-style:none;margin:0}.glist a{height:100%;display:flex;flex-direction:column;gap:12px;padding:28px;background:#fff;border:1px solid #e7dfd8;border-radius:16px}.glist strong{font-size:21px;line-height:1.45}.section-head{padding-bottom:16px;border-bottom:1px solid #e7dfd8;margin-bottom:24px}
''',
'journal': '''
.jlist{display:grid;grid-template-columns:1.2fr 1fr;gap:24px;padding:0}.jlist>li{list-style:none;border:1px solid #e7dfd8;border-radius:16px;padding:28px;background:#fff;margin:0}.jlist:has(>li:first-child:not([hidden]))>li:first-child{grid-row:span 3;background:#f5f0e9;padding:40px}.jlist>li:first-child h2{font-size:32px}.jlist time{color:#A51217;font-weight:600}.jlist a{line-height:1.5}
''',
'reading': '''
main>.hero .wrap{max-width:960px;text-align:left}main>.section.wrap{max-width:860px;padding-top:32px;padding-bottom:32px}main>.section.wrap p,main>.section.wrap li{font-size:18px;line-height:1.85}main>.section.wrap h2{margin:32px 0 20px}main>.section.wrap h3{margin-top:28px}main>.section.wrap table{font-size:16px}main>.section.wrap blockquote{border-left:4px solid #A51217;background:#f5f0e9;padding:24px}
''',
'news': '''
main>.hero .wrap{max-width:980px}main>.section.wrap{max-width:860px;padding-top:32px;padding-bottom:32px}main>.section.wrap p,main>.section.wrap li{font-size:18px;line-height:1.85}main>.section.wrap h2{border-bottom:1px solid #e7dfd8;padding-bottom:16px}time{font-variant-numeric:tabular-nums}
''',
 'team': '''
.founder{display:grid;grid-template-columns:minmax(240px,.7fr) minmax(0,1.3fr);gap:48px;align-items:start}.f-photo{width:100%;height:auto;aspect-ratio:3/4;object-fit:cover;border-radius:20px}.f-copy{padding-top:20px}.f-moments{display:grid;grid-template-columns:1fr 1fr;gap:16px}.people.two{display:grid;grid-template-columns:1fr 1fr;gap:24px}.people .p{display:grid;grid-template-columns:140px minmax(0,1fr);gap:24px;padding:24px;border:1px solid #e7dfd8;border-radius:16px;background:#fff}.people .p>img{width:140px;height:180px;object-fit:cover;border-radius:12px}
''',
'stories': '''
.filters{display:flex;justify-content:center;gap:12px;margin:32px auto}.grid{display:grid;grid-template-columns:1fr 1fr;gap:28px}.story{padding:36px;background:#fff;border:1px solid #e7dfd8;border-top:4px solid #A51217;border-radius:18px}.story blockquote{font-size:22px;line-height:1.65;margin:0 0 24px}.story img{border-radius:12px}
''',
'gallery': '''
.cs{height:auto;min-height:0;padding:56px 0 32px;overflow:visible;background:#fbf9f6}.stage{position:static;height:auto;min-height:0;max-width:1000px;margin:auto;padding:0 24px;display:block;transform:none}.scene{display:none}.copy.c1,.copy.c2{position:static;opacity:1;visibility:visible;transform:none;max-width:850px;margin:0 auto 28px;text-align:center;color:#1b1a19}.copy.c1 h1,.copy.c2 h2{color:#1b1a19}.hint{display:none}#all{padding-top:24px}#all .grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}#all .g{border:1px solid #e7dfd8;background:#fff;border-radius:14px;overflow:hidden;padding:0;text-align:left}#all .g img{width:100%;aspect-ratio:4/3;object-fit:cover;height:auto}#all .g span{display:block;padding:14px}.lb{max-width:1100px;width:92vw;border:0;border-radius:18px;padding:24px}.lb[open]{display:grid;grid-template-columns:minmax(0,3fr) minmax(180px,1fr);gap:24px}.lb>img{width:100%;height:auto;max-height:75vh;object-fit:contain;grid-row:1/span 2}.lb .cap{align-self:center;line-height:1.7}.lb .nav{grid-column:2;align-self:end}.lb .x{position:absolute;right:10px;top:10px}
''',
'login': '''
.login{max-width:1000px;padding-top:72px;padding-bottom:100px;text-align:center}.login>h1{max-width:760px;margin:16px auto 40px}.doors{display:grid;grid-template-columns:1fr 1fr;gap:28px;text-align:left}.door{padding:36px;border:1px solid #e7dfd8;border-radius:20px;display:flex;flex-direction:column;align-items:flex-start;gap:12px;background:#fff}.door:first-child{border-top:4px solid #A51217}.door p{flex:1}.door .btn{margin-top:16px}.help{margin-top:28px}
''',
'student': '''
.pt-grid{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:start}.pt-grid>.card{grid-column:span 4;padding:28px;border:1px solid #e7dfd8;border-radius:16px;background:#fff}.pt-grid>.todo{grid-column:span 5}.pt-grid>.advisor{grid-column:span 3}.pt-grid>.where{grid-column:span 4}.pt-grid>.refer-friend{grid-column:1/-1}.pt-head{padding-bottom:28px;border-bottom:1px solid #e7dfd8;margin-bottom:32px}.todos li,.list li{padding:14px 0;border-bottom:1px solid #eee7e1}.where .steps{display:grid;grid-template-columns:1fr}.pt-grid h2{font-size:24px}
''',
'partner': '''
[data-dash]{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:24px;align-items:start}.pp-stats{grid-column:1/-1;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}.pp-stats>*{padding:28px;border-radius:16px;background:#fff;border:1px solid #e7dfd8}[data-dash]>.card{grid-column:1/-1;border:1px solid #e7dfd8;border-radius:16px;padding:28px;background:#fff}[data-dash]>.sharekit{grid-column:span 8}[data-dash]>#refer{grid-column:span 4}.sharekit .groups{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}.tbl{overflow-x:auto}.rs{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:24px}
''',
'documents': '''
.dc>.wrap{max-width:1000px}.docs{display:grid;grid-template-columns:1fr 1fr;gap:24px;padding:0}.doc{padding:28px;border:1px solid #e7dfd8;border-radius:16px;background:#fff;list-style:none}.doc-up{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
''',
'directory': '''
main>.hero{text-align:center}main>.hero .wrap{max-width:1000px}.groups{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:28px}.groups>*{padding:28px;background:#fff;border:1px solid #e7dfd8;border-radius:16px}main .grid{gap:24px}main .grid>article,main .grid>a{padding:24px;border:1px solid #e7dfd8;border-radius:16px;background:#fff}
''',
'destination': '''
main>.hero .wrap{max-width:1100px}.banner{max-width:1216px;border-radius:20px;overflow:hidden;margin-top:32px;margin-bottom:48px}.banner img{width:100%;height:auto;max-height:420px;object-fit:cover}main .grid{gap:24px}main .grid>article{background:#fff;border:1px solid #e7dfd8;border-radius:16px;padding:28px}.links{padding-top:32px;padding-bottom:32px;border-top:1px solid #e7dfd8}.why{background:#f5f0e9;border-radius:20px;padding:32px}
''',
'university': '''
main>.hero .wrap{max-width:1100px}.u-photo{border-radius:20px;overflow:hidden;max-width:1216px;margin-top:32px}.u-photo img{width:100%;height:auto;max-height:420px;object-fit:cover}.plain{max-width:1000px;padding-top:40px;padding-bottom:40px}.plain p{font-size:18px;line-height:1.8}main .grid{gap:24px}main .grid>article{padding:28px;border:1px solid #e7dfd8;border-radius:16px;background:#fff}main table{font-variant-numeric:tabular-nums}
''',
'india-detail': '''
main>.hero .wrap{max-width:1100px}.tbars{margin-top:32px;margin-bottom:48px;background:#fff;border:1px solid #e7dfd8;border-radius:20px;padding:28px}.imap-zone{padding:32px 0;background:#f5f0e9}main .grid{gap:24px}main .grid>article{padding:24px;background:#fff;border:1px solid #e7dfd8;border-radius:16px}main .faq{max-width:960px}.section.light{border-bottom:1px solid #eee7e1}
'''
}
rules['tools']=rules['directory']+'\nmain .grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}main .grid>a,main .grid>article{display:flex;flex-direction:column;min-height:230px;padding:28px}main .grid h2,main .grid h3{font-size:23px}\n'
rules['policy']=rules['reading'];rules['service-detail']=rules['career'].split('.price-grid')[1] if False else rules['destination']
rules['assessment-entry']=rules['assessment'];rules['partner-info']=rules['login']
rules['tools']+='\n.flow{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}.grp{padding:28px;border:1px solid #e7dfd8;border-radius:18px;background:#fff;display:flex;flex-direction:column;gap:20px}.grp .q{display:flex;gap:16px;align-items:center}.grp .q h2{font-size:24px}.grp .n{display:grid;place-items:center;width:44px;height:44px;background:#f8e9e9;border-radius:12px;color:#A51217;flex:none}.grp .row{display:grid;gap:16px;grid-template-columns:1fr}.grp .row>a{display:block;padding:20px;border:1px solid #e7dfd8;border-radius:12px;background:#fbf9f6}\n'
rules['partner-info']='\n.rp>.wrap{max-width:1160px}.rp h1{max-width:850px}.rp .grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}.rp .card{padding:28px;border:1px solid #e7dfd8;background:#fff;border-radius:16px}.rp .reward{background:#f8e9e9;border-top:4px solid #A51217}.rp form{max-width:720px;margin:32px auto;padding:32px;background:#fff;border:1px solid #e7dfd8;border-radius:20px}\n'
rules['policy']='\n.legal{max-width:860px;margin:auto;background:#fff;border:1px solid #e7dfd8;border-radius:16px;padding:40px}.legal p,.legal li{font-size:18px;line-height:1.85}.legal h2{margin-top:32px;padding-bottom:16px;border-bottom:1px solid #e7dfd8}\n'
rules['service-detail']='\n.hero-grid{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(300px,.8fr);gap:48px;align-items:start}.hero-grid .checkout{padding:28px;border:1px solid #e7dfd8;border-top:4px solid #A51217;border-radius:16px;background:#fff}.incl{padding:24px 24px 24px 44px;border-radius:16px;background:#f5f0e9}.incl li{padding:8px 0}.o-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}.o-grid>a{padding:24px;background:#fff;border:1px solid #e7dfd8;border-radius:16px}\n'
rules['assessment-entry']='\n.as-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:28px}.as-grid>*{padding:32px;background:#fff;border:1px solid #e7dfd8;border-radius:18px}.as-grid h2{font-size:26px}.as-grid .btn{margin-top:24px}\n'
rules['gallery']+='\n.copy.c1{padding-top:0}.lb{background:#fff}.lb .cap{color:#1b1a19;text-align:left;padding:16px}\n'

out=['/* Dedicated compositions. Selectors deliberately outrank earlier phase layers. */']
for key,css in rules.items():
 prefix='body.phase8[data-responsive-page][data-stitch-layout="'+key+'"] '
 import re
 for block in css.split('}'):
  if '{' not in block:continue
  selector,body=block.split('{',1)
  out.append(','.join(prefix+x.strip() for x in selector.strip().split(','))+'{'+body+'}')
# One breakpoint contract across the individual compositions; no hidden-state override.
keys=list(rules)
p='body.phase8[data-responsive-page][data-stitch-layout] '
out.append('@media(max-width:1050px){'+p+'.m-form{grid-template-columns:repeat(2,minmax(0,1fr))}'+p+'.journey{grid-template-columns:1fr}'+p+'.dd-body .path{grid-template-columns:repeat(3,minmax(0,1fr))}'+p+'.people .p{grid-template-columns:1fr}'+p+'.pt-grid>.card{grid-column:span 6}'+p+'#all .grid{grid-template-columns:repeat(3,minmax(0,1fr))}'+p+'.sharekit .groups{grid-template-columns:1fr}}')
out.append('@media(max-width:760px){')
for sel in ['.flow','.hero-grid','.o-grid','.as-grid','.stitch-career-top','.split','.price-grid','.rmh-pillars','.rm-steps','.two','.plans','.pred','.calc','.emi','#start','.pe>.wrap.narrow','.hp-dreams','.dd-body .path','.life .cards','.pc-soft .two','.glist','.jlist','.founder','.people.two','.doors','.docs','.groups','.m-form','.m-out']:
 out.append(p+sel+'{grid-template-columns:1fr;gap:20px}')
out.append(p+'.stitch-career-top .cc-book{grid-column:auto;grid-row:auto}'+p+'.stitch-career-top{padding:32px 20px}'+p+'.stitch-career-top .cc-hero-copy,'+p+'.stitch-career-top .cc-proof,'+p+'.stitch-career-top .cc-book-grid>div{grid-column:auto;grid-row:auto;margin:0;border-radius:16px;border:1px solid #e7dfd8;padding:24px}'+p+'.stitch-career-top .cc-hero-copy{padding:0;border:0}'+p+'.cc-proof{grid-template-columns:1fr}'+p+'.controls{position:static}'+p+'#start>*,'+p+'.pe>.wrap.narrow>*{grid-column:auto;grid-row:auto}'+p+'.compare{grid-column:auto}'+p+'.dd-picks,'+p+'#all .grid,'+p+'.grid{grid-template-columns:repeat(2,minmax(0,1fr))}'+p+'.sm-band .grid{grid-template-columns:1fr 1fr}'+p+'.jlist>li:first-child{grid-row:auto;padding:28px}'+p+'.jlist>li:first-child h2{font-size:26px}'+p+'.pt-grid,'+p+'[data-dash]{grid-template-columns:1fr}'+p+'.pt-grid>.card,'+p+'.pt-grid>.refer-friend,'+p+'[data-dash]>.card,'+p+'.pp-stats{grid-column:auto}'+p+'.pp-stats{grid-template-columns:1fr}'+p+'.rs{grid-template-columns:1fr}'+p+'.lb[open]{grid-template-columns:1fr}'+p+'.lb>img,'+p+'.lb .nav{grid-row:auto;grid-column:auto}'+p+'.qs,'+p+'.pe-form,'+p+'.hp-form{padding:20px}'+p+'.f-photo{max-width:360px;margin:auto}'+p+'.jump{flex-wrap:wrap}}')
out.append('@media(max-width:760px){'+p+'[data-dash]>#refer{grid-column:1/-1}'+p+'[data-dash]>.sharekit{grid-column:1/-1}}')
out.append('@media(max-width:760px){'+p+'.rp .grid{grid-template-columns:1fr}'+p+'.rp form{padding:20px}}')
out.append('@media(max-width:480px){'+p+'.grid,'+p+'.sm-band .grid{grid-template-columns:1fr}'+p+'#all .grid{grid-template-columns:1fr 1fr}'+p+'.dd-picks{grid-template-columns:1fr 1fr}'+p+'.lb{padding:16px}'+p+'.story{padding:24px}}')
out.append('/* Never reveal a gated, filtered or inactive original element. */\nbody.phase8[data-stitch-layout] [hidden]{display:none!important}')
Path('stitch-layouts/layouts.css').write_text('\n'.join(out)+'\n')

p='body.phase8[data-responsive-page][data-stitch-layout="india"] '
with Path('stitch-layouts/layouts.css').open('a') as f:
 f.write('@media(max-width:760px){'+p+'.ex-body{grid-template-columns:minmax(0,1fr)}'+p+'.ex-map{height:420px}'+p+'.ex-panel{height:auto;max-height:360px;border-left:0;border-top:1px solid #e7dfd8}'+p+'.ex-top,'+p+'.ex-filters{padding:16px}'+p+'.split-copy{margin-bottom:28px}'+p+'.split-map{border-radius:16px}}\n')
