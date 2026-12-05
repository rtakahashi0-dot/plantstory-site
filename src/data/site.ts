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
  // Kit（メール配信）の登録フォームのID。空のあいだは、記事内のダウンロードフォームを出さない。
  // Kitでフォームを作り、確認メールにPDFを付けたら、そのフォームのIDを入れる（手順は docs/kit-download-setup.md）。
  kitFormId: '',
  // プライバシーポリシーに載せる運営者の情報。個人情報保護法の公表事項と、特定電子メール法の表示事項に当たる。
  // 空のあいだは /privacy/ に〔 〕つきの空欄が出るので、公開前に必ず埋める。
  operator: {
    name: '',
    address: '',
    contact: '',
  },
};

export const STEPS = [
  { slug: 'handling', name: '原料投入', note: '粉・液の受入れ、計量、供給、搬送の工程' },
  { slug: 'dissolving', name: '溶解', note: '粉や液、炭酸ガスを溶かし込む工程' },
  { slug: 'deaeration', name: '脱気', note: '水や製品から酸素を抜く工程' },
  { slug: 'homogenizing', name: '均質化', note: '油滴や粒子を細かくそろえる工程' },
  { slug: 'sterilization', name: '殺菌', note: 'UHT、直接加熱、非加熱の殺菌' },
  { slug: 'cip', name: 'CIP・洗浄', note: '定置洗浄と、その前後の押し出し' },
] as const;

export type StepSlug = (typeof STEPS)[number]['slug'];
export const stepName = (s?: string) => (s ? (STEPS.find((x) => x.slug === s)?.name ?? s) : '');

// maker: 特定の海外メーカーの装置・技術を一次資料から読む。
// survey: 方式やメーカーを比べ、選び方を整理する。
export const KINDS = [
  { slug: 'survey', name: '比較・選び方', note: '既存のやり方とメーカーを比べ、選び方をまとめた記事' },
  { slug: 'maker', name: '装置・メーカー紹介', note: '海外メーカーの装置や技術を、一次資料から読む記事' },
] as const;

export type KindSlug = (typeof KINDS)[number]['slug'];
export const kindName = (s: string) => KINDS.find((x) => x.slug === s)?.name ?? s;
