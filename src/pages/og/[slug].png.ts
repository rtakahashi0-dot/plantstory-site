import type { APIRoute, GetStaticPaths } from 'astro';
import { getCollection } from 'astro:content';
import { renderArticleOg } from '../../lib/og-image';

export const GET: APIRoute = async ({ props }) => {
  const png = await renderArticleOg(props.title);
  return new Response(png, {
    headers: {
      'Content-Type': 'image/png',
      'Cache-Control': 'public, max-age=31536000, immutable',
    },
  });
};

export const getStaticPaths = (async () => {
  const items = await getCollection('articles', (a) => !a.data.draft);
  return items.map((a) => ({
    params: { slug: a.id },
    props: { title: a.data.title },
  }));
}) satisfies GetStaticPaths;
