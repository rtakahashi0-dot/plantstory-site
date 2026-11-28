import type { APIRoute } from 'astro';
const bots = ['GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'PerplexityBot', 'Perplexity-User', 'ClaudeBot', 'Claude-User', 'Claude-SearchBot', 'anthropic-ai', 'Google-Extended', 'Googlebot', 'Bingbot', 'Applebot', 'Applebot-Extended', 'DuckAssistBot', 'Amazonbot', 'Meta-ExternalAgent', 'MistralAI-User', 'cohere-ai', 'CCBot'];
export const GET: APIRoute = ({ site }) => {
  const lines = bots.flatMap((b) => [`User-agent: ${b}`, 'Allow: /', '']);
  lines.push('User-agent: *', 'Allow: /', '', `Sitemap: ${new URL('sitemap-index.xml', site)}`, '');
  return new Response(lines.join('\n'), { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
};
