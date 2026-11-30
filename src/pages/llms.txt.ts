import type { APIRoute } from 'astro';
import { getCollection } from 'astro:content';
import { SITE, STEPS, KINDS, stepName, kindName } from '../data/site';
export const GET: APIRoute = async () => {
  const items = (await getCollection('articles', (a) => !a.data.draft)).sort((a, b) => +b.data.published - +a.data.published);
  const out = [
    `# ${SITE.name}`, '', `> ${SITE.description}`, '',
    '海外の食品・飲料の製造技術（溶解、脱気、均質化、殺菌、CIP）を、工場の技術者の目線で読む記事を載せています。各記事の末尾に、出典と確認日があります。', '',
    '## 記事の種類', '',
    ...KINDS.map((k) => `- [${k.name}](${SITE.url}/kind/${k.slug}/): ${k.note}`), '',
    '## 記事', '',
    ...items.map((a) => `- [${a.data.title}](${SITE.url}/articles/${a.id}/): ${kindName(a.data.kind)}${a.data.step.length ? ` · ${a.data.step.map(stepName).join('・')}` : ''}。${a.data.description}`), '',
    '## 工程', '',
    ...STEPS.map((s) => `- [${s.name}](${SITE.url}/process/${s.slug}/): ${s.note}`), '',
    '## このサイトについて', '', `- [このサイトについて](${SITE.url}/about/)`, '',
  ];
  return new Response(out.join('\n'), { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
};
