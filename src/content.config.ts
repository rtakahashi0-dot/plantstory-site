import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const STEP = z.enum(['handling', 'dissolving', 'deaeration', 'homogenizing', 'sterilization', 'cip']);

const articles = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/articles' }),
  schema: z.object({
    title: z.string(),
    dek: z.string(),
    description: z.string(),
    // 読む人がこの記事で得られること。一文。画面には出さない。
    purpose: z.string(),
    // maker: 装置を読む（1社の装置、または1つの装置技術を複数メーカーの例で）。survey: 方式を比べて選ぶ。ラベルは site.ts の KINDS。
    // maker 項目は、1社を扱う maker 記事では書く。装置技術を複数メーカーの例で紹介する記事では省く。
    kind: z.enum(['maker', 'survey']),
    // 工程に属さない調査記事は省略してよい。複数の工程にまたがる記事は配列で書く（先頭がパンくずに出る主工程）。
    // 読み込み後は常に配列になる。
    step: z
      .union([STEP, z.array(STEP)])
      .optional()
      .transform((v) => (v === undefined ? [] : Array.isArray(v) ? v : [v])),
    published: z.coerce.date(),
    updated: z.coerce.date(),
    maker: z.object({ name: z.string(), url: z.string().url(), country: z.string() }).optional(),
    related: z.array(z.string()).default([]),
    figure: z.string().optional(),
    // 一覧用の小さい図。自作の模式図か、転載条件が確認できたローカル画像。ホットリンクはしない。
    thumb: z.string().optional(),
    thumbAlt: z.string().optional(),
    keywords: z.array(z.string()).default([]),
    draft: z.boolean().default(false),
  }),
});

export const collections = { articles };
