/** 見本 PNG を指定フォルダへ書き出す。公開はしない。 */
import { mkdir, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { pickFontSize, renderArticleOg, renderDefaultOg } from '../src/lib/og-image.ts';

const outDir = process.argv[2] ?? '/workspace/tmp-og';

const samples: { file: string; title: string }[] = [
  {
    file: 'ai-design-log-na-beer.png',
    title: 'AIエージェントは設備の要件定義から見積依頼書まで書けるか　ノンアルビールの設備で試した1回目',
  },
  {
    file: 'beverage-process-makers.png',
    title: '清涼飲料ラインの原料ハンドリング・調合・液処理メーカー（一式・液処理専業・単体機器）の違いと選び方',
  },
  {
    file: 'fruit-yogurt-process.png',
    title: '果肉入りヨーグルトの製造工程と設備設計',
  },
];

await mkdir(outDir, { recursive: true });
await writeFile(path.join(outDir, 'og-default-v2.png'), await renderDefaultOg());
console.log('wrote og-default-v2.png');
for (const s of samples) {
  const { size, lines } = pickFontSize(s.title);
  console.log(`${s.file}: font=${size} lines=${JSON.stringify(lines)}`);
  await writeFile(path.join(outDir, s.file), await renderArticleOg(s.title));
  console.log('wrote', s.file);
}
