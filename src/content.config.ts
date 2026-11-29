import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const articles = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/articles' }),
  schema: z.object({
    title: z.string(),
    dek: z.string(),
    description: z.string(),
    step: z.enum(['dissolving', 'deaeration', 'homogenizing', 'sterilization', 'cip']),
    published: z.coerce.date(),
    updated: z.coerce.date(),
    maker: z.object({ name: z.string(), url: z.string().url(), country: z.string() }),
    figure: z.string().optional(),
    keywords: z.array(z.string()).default([]),
    draft: z.boolean().default(false),
  }),
});

export const collections = { articles };
