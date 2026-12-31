// Réunit le programme, le son et la page dans un seul fichier : ../film-3d.html
import {readFileSync as lis,writeFileSync,unlinkSync} from 'fs';
const data=JSON.stringify({minutage:JSON.parse(lis('minutage.json')),levres:JSON.parse(lis('levres.json'))}),js=lis('film.js','utf8').replaceAll('</script','<\\/script');
writeFileSync('../film-3d.html',lis('page.html','utf8').replace('@@DATA@@',()=>data).replace('@@JS@@',()=>js).replace('@@SON@@',()=>'data:audio/mp4;base64,'+lis('son.m4a').toString('base64')));unlinkSync('film.js');
