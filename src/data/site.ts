export const SITE = {
  name: 'plantstory',
  url: 'https://plantstory.net',
  tagline: '海外の食品・飲料の製造技術の“今”と“これから”',
  description: '海外の食品・飲料の製造技術を、日本語でまとめています。個人運営です。',
  xHandle: 'plantstorynet',
  xUrl: 'https://x.com/plantstorynet',
  // 著者名が決まったら入れる。空のあいだは署名を出さず、JSON-LDの author はサイト（Organization）になる。
  authorName: '',
  // 問い合わせフォームの送信先（Formspree などのURL）。空のあいだはフォームを出さない。
  formAction: '',
};

export const STEPS = [
  { slug: 'dissolving', name: '溶解', note: '粉や液、炭酸ガスを溶かし込む工程' },
  { slug: 'deaeration', name: '脱気', note: '水や製品から酸素を抜く工程' },
  { slug: 'homogenizing', name: '均質化', note: '油滴や粒子を細かくそろえる工程' },
  { slug: 'sterilization', name: '殺菌', note: 'UHT、直接加熱、非加熱の殺菌' },
  { slug: 'cip', name: 'CIP・洗浄', note: '定置洗浄と、その前後の押し出し' },
] as const;

export type StepSlug = (typeof STEPS)[number]['slug'];
export const stepName = (s: string) => STEPS.find((x) => x.slug === s)?.name ?? s;
