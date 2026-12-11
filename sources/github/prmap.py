import json,re
prs={i['number']:i for i in json.load(open('pr1.json'))['items']}
commits=json.load(open('commits_mcb.json'))
T={
'muzio1550':[445],'rossi1537':[451],'augustoni1612':[452],'pagni444':[454],
'klingenberg1675':[455,490,496,687,695,931],'starhemberg1721':[463,1222],'riva1722':[475],
'quemnovit1627':[483,588],'petkum1665':[484,500,689,699,1297],'bonde1676':[485,486,525,1719,1779,1797],
'zobel1629':[],'gerlach1252':[686,930,1047,1224,1226,1246,1278,1282,1326],'pentz1636':[522,558,974,1179],
'heespen1676':[523],'magdeburg1647':[524,558,688,1223,1240],'ormond1678':[526],
'gonzaga1549/mcbratney_27may1549':[684],'corsi1513':[685,698,1186],'renard1549/vienna':[707,740],
'milan1494/niccolini':[797],'ercole1547':[933],'ostermann1737':[935,1013,1221],'rosenkrantz1629':[956],
'baselanv9':[957],'vocbatavia':[996],'fenian1885letter2':[997],
'zablocki1780':[1216,1237,1242,1280,1284,1318],'ogrodzki1774':[1227,1244,1298,1325],
'oginski1772':[1228,1245,1294,1295],'jablonowski1791':[1238,1243]}
ISS={'muzio1550':[405],'pagni444':[426],'augustoni1612':[427],'rossi1537':[428],'klingenberg1675':[424],
'starhemberg1721':[425,432],'riva1722':[429,430,433],'gerlach1252':[439],'petkum1665':[443,444],
'quemnovit1627':[450],'bonde1676':[453,476],'zobel1629':[456]}
out={}
for t,L in T.items():
    rows=[]
    for n in L:
        p=prs[n]; m=(p['pull_request'].get('merged_at') or '')[:10]
        how='merged on GitHub' if m else ''
        if not m:
            hits=[c for c in commits if re.search(r'#%d\b'%n,c[2])]
            if hits: m=hits[0][0]; how='integrated by maintainer commit'
            else: how='closed; content on main, landing date not found by commit search'
        rows.append({'pr':n,'date':m,'how':how,'title':p['title']})
    out[t]={'prs':rows,'issues':ISS.get(t,[])}
json.dump(out,open('prmap.json','w'),indent=1)
for t,v in out.items():
    print(t,'|',', '.join(f"#{r['pr']} {r['date'] or '?'}{'' if r['how']=='merged on GitHub' else ('*' if 'integrated' in r['how'] else '?')}" for r in v['prs']),'| issues',v['issues'])
