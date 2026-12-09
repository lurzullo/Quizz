import fs from 'fs';
import {feature} from 'topojson-client';
import {geoMercator, geoPath, geoCentroid, geoArea, geoDistance} from 'd3-geo';
const read=p=>JSON.parse(fs.readFileSync(p));
const meta=read('node_modules/world-countries/countries.json');
const topo=read('node_modules/world-atlas/countries-50m.json');
const feats=feature(topo,topo.objects.countries).features;
// code|nom|capitale|continent|forme (1 = assez reconnaissable)
const L=`FR|France|Paris|eu|1
ES|Espagne|Madrid|eu|1
PT|Portugal|Lisbonne|eu|1
IT|Italie|Rome|eu|1
DE|Allemagne|Berlin|eu|1
GB|Royaume-Uni|Londres|eu|1
IE|Irlande|Dublin|eu|1
BE|Belgique|Bruxelles|eu|1
NL|Pays-Bas|Amsterdam|eu|1
LU|Luxembourg|Luxembourg|eu|0
CH|Suisse|Berne|eu|1
AT|Autriche|Vienne|eu|1
PL|Pologne|Varsovie|eu|1
CZ|Tchéquie|Prague|eu|1
SK|Slovaquie|Bratislava|eu|0
HU|Hongrie|Budapest|eu|0
RO|Roumanie|Bucarest|eu|1
BG|Bulgarie|Sofia|eu|1
GR|Grèce|Athènes|eu|1
HR|Croatie|Zagreb|eu|1
RS|Serbie|Belgrade|eu|0
SI|Slovénie|Ljubljana|eu|0
AL|Albanie|Tirana|eu|0
UA|Ukraine|Kyiv|eu|1
BY|Biélorussie|Minsk|eu|0
LT|Lituanie|Vilnius|eu|0
LV|Lettonie|Riga|eu|0
EE|Estonie|Tallinn|eu|1
FI|Finlande|Helsinki|eu|1
SE|Suède|Stockholm|eu|1
NO|Norvège|Oslo|eu|1
DK|Danemark|Copenhague|eu|1
IS|Islande|Reykjavik|eu|1
RU|Russie|Moscou|eu|1
TR|Turquie|Ankara|as|1
CN|Chine|Pékin|as|1
JP|Japon|Tokyo|as|1
KR|Corée du Sud|Séoul|as|1
KP|Corée du Nord|Pyongyang|as|0
IN|Inde|New Delhi|as|1
PK|Pakistan|Islamabad|as|1
BD|Bangladesh|Dacca|as|0
NP|Népal|Katmandou|as|1
TH|Thaïlande|Bangkok|as|1
VN|Viêt Nam|Hanoï|as|1
KH|Cambodge|Phnom Penh|as|0
LA|Laos|Vientiane|as|0
PH|Philippines|Manille|as|1
ID|Indonésie|Jakarta|as|1
MN|Mongolie|Oulan-Bator|as|1
KZ|Kazakhstan|Astana|as|1
IR|Iran|Téhéran|as|1
IQ|Irak|Bagdad|as|1
SA|Arabie saoudite|Riyad|as|1
JO|Jordanie|Amman|as|0
LB|Liban|Beyrouth|as|0
AE|Émirats arabes unis|Abou Dabi|as|0
QA|Qatar|Doha|as|1
AF|Afghanistan|Kaboul|as|1
LK|Sri Lanka|Sri Jayawardenepura Kotte|as|1
EG|Égypte|Le Caire|af|1
MA|Maroc|Rabat|af|0
DZ|Algérie|Alger|af|1
TN|Tunisie|Tunis|af|1
LY|Libye|Tripoli|af|1
SN|Sénégal|Dakar|af|1
ML|Mali|Bamako|af|1
CI|Côte d’Ivoire|Yamoussoukro|af|0
GH|Ghana|Accra|af|0
NG|Nigeria|Abuja|af|1
CM|Cameroun|Yaoundé|af|1
CD|RD Congo|Kinshasa|af|1
ET|Éthiopie|Addis-Abeba|af|1
KE|Kenya|Nairobi|af|1
TZ|Tanzanie|Dodoma|af|0
AO|Angola|Luanda|af|1
ZA|Afrique du Sud|Pretoria|af|1
MG|Madagascar|Antananarivo|af|1
SO|Somalie|Mogadiscio|af|1
TD|Tchad|N’Djamena|af|0
NE|Niger|Niamey|af|0
CA|Canada|Ottawa|am|1
US|États-Unis|Washington|am|1
MX|Mexique|Mexico|am|1
CU|Cuba|La Havane|am|1
GT|Guatemala|Guatemala|am|0
PA|Panama|Panama|am|1
CR|Costa Rica|San José|am|0
CO|Colombie|Bogota|am|1
VE|Venezuela|Caracas|am|1
PE|Pérou|Lima|am|1
EC|Équateur|Quito|am|0
BR|Brésil|Brasilia|am|1
BO|Bolivie|Sucre|am|0
CL|Chili|Santiago|am|1
AR|Argentine|Buenos Aires|am|1
UY|Uruguay|Montevideo|am|0
PY|Paraguay|Asuncion|am|0
JM|Jamaïque|Kingston|am|1
AU|Australie|Canberra|oc|1
NZ|Nouvelle-Zélande|Wellington|oc|1
PG|Papouasie-Nouvelle-Guinée|Port Moresby|oc|1
FJ|Fidji|Suva|oc|0`;
const out=[];
for(const line of L.split('\n')){
  const [code,name,cap,cont,sh]=line.split('|');
  const m=meta.find(x=>x.cca2===code);
  const flag=fs.readFileSync(`node_modules/flag-icons/flags/4x3/${code.toLowerCase()}.svg`,'utf8');
  const c={c:code,n:name,k:cap,r:cont,f:flag};
  if(sh==='1'){
    const f=feats.find(x=>x.id===m.ccn3);
    if(!f) throw new Error('no shape '+code);
    let polys=f.geometry.type==='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates;
    const P=polys.map(p=>{const g={type:'Polygon',coordinates:p};return {p,a:geoArea(g),ct:geoCentroid(g)}}).sort((a,b)=>b.a-a.a);
    const max={ID:.5,JP:.32,PH:.25,NZ:.25,RU:2,CA:1,MY:.3,FR:.18,NO:.25,ES:.2,PT:.1,US:.4,CL:.6,NL:.1,DK:.1}[code]??.3;
    polys=P.filter(x=>geoDistance(x.ct,P[0].ct)<=max && x.a>P[0].a*0.002).map(x=>x.p);
    const g={type:'MultiPolygon',coordinates:polys};
    const proj=geoMercator().rotate([-P[0].ct[0],0]).fitExtent([[6,6],[294,294]],g);
    c.s=geoPath(proj).digits(1)(g);
  }
  out.push(c);
}
fs.writeFileSync('src/countries.json',JSON.stringify(out));
console.log(out.length, out.filter(c=>c.s).length, 'flags KB', (out.reduce((a,c)=>a+c.f.length,0)/1024)|0,'shapes KB',(out.reduce((a,c)=>a+(c.s||'').length,0)/1024)|0);
// planche de contrôle
fs.writeFileSync('src/sheet.html','<body style="display:flex;flex-wrap:wrap;margin:0;font:11px sans-serif">'+out.filter(c=>c.s).map(c=>`<div style="width:120px"><svg viewBox="0 0 300 300" width="120"><path d="${c.s}"/></svg>${c.n}</div>`).join(''));
