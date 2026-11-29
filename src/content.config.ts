import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const articles = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/articles' }),
  schema: z.object({
    title: z.string(),
    dek: z.string(),
    description: z.string(),
    // 読む人がこの記事で得られること。一文。画面には出さない。
    purpose: z.string(),
    // maker: 特定メーカーの装置を読む。survey: 方式を比べて選ぶ。ラベルは site.ts の KINDS。
    kind: z.enum(['maker', 'survey']),
    // 工程に属さない調査記事は省略してよい。
    step: z.enum(['handling', 'dissolving', 'deaeration', 'homogenizing', 'sterilization', 'cip']).optional(),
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
  }).refine((d) => d.kind !== 'maker' || !!d.maker, {
    message: 'kind: maker の記事には maker が要る',
  }),
});

export const collections = { articles };
