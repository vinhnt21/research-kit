// Post-build step: pre-renders each route into static HTML and writes the
// discovery surfaces (robots.txt, sitemap.xml, markdown twins, llms.txt,
// llms-full.txt) from the same route table and repository markdown the site uses.
import { execFileSync } from 'node:child_process';
import { readFileSync, rmSync, writeFileSync } from 'node:fs';
import { dirname, join, normalize, posix } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const webDir = join(dirname(fileURLToPath(import.meta.url)), '..');
const repoDir = join(webDir, '..');
const outDir = join(webDir, 'dist');
const ssrDir = join(webDir, 'dist-ssr');

const { render } = await import(pathToFileURL(join(ssrDir, 'entry-server.js')).href);
const { routeMeta, SITE_ORIGIN, SITE_NAME, REPO_URL } = await import(
  pathToFileURL(join(webDir, 'src/data/routeMeta.js')).href
);
const { content } = await import(pathToFileURL(join(webDir, 'src/data/content.js')).href);

const RAW_URL = 'https://raw.githubusercontent.com/vinhnt21/research-kit/main';
const today = new Date().toISOString().slice(0, 10);

function lastUpdated(...files) {
  const dates = files.map((file) => {
    try {
      return execFileSync('git', ['log', '-1', '--format=%cs', '--', file], { cwd: repoDir })
        .toString()
        .trim();
    } catch {
      return '';
    }
  });
  return dates.filter(Boolean).sort().at(-1) || today;
}

const escapeAttr = (value) =>
  value.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

// ---------------------------------------------------------------- markdown twins
const twinTargets = {
  'README.md': '/index.md',
  'README.vi.md': '/index.vi.md',
  'documents/guide.md': '/docs.md',
  'documents/guide.vi.md': '/docs.vi.md',
};

// Rewrites repository-relative links so the markdown works outside GitHub.
function absolutizeLinks(markdown, sourceFile) {
  const baseDir = posix.dirname(sourceFile);
  const resolveTarget = (target) => {
    if (/^([a-z]+:|#|\/\/)/i.test(target)) return target;
    const [pathPart, hash = ''] = target.split('#');
    const repoPath = normalize(posix.join(baseDir, pathPart)).replace(/\\/g, '/');
    const suffix = hash ? `#${hash}` : '';
    if (twinTargets[repoPath]) return `${SITE_ORIGIN}${twinTargets[repoPath]}${suffix}`;
    if (/\.(svg|png|jpe?g|gif|webp)$/i.test(repoPath)) return `${RAW_URL}/${repoPath}`;
    return `${REPO_URL}/blob/main/${repoPath}${suffix}`;
  };
  return markdown
    .replace(/\]\(([^)\s]+)(\s+"[^"]*")?\)/g, (_, target, title = '') => `](${resolveTarget(target)}${title})`)
    .replace(/\b(src|srcset|href)="([^"]+)"/g, (_, attr, target) => `${attr}="${resolveTarget(target)}"`);
}

function withHeader(markdown, { title, canonical, updated }) {
  return `---\ntitle: ${JSON.stringify(title)}\ncanonical: ${canonical}\nlast_updated: ${updated}\n---\n\n${markdown.trim()}\n`;
}

function roadmapMarkdown() {
  const r = content.en.roadmap;
  const news = content.en.news;
  const lines = [
    `# ${routeMeta.roadmap.title}`,
    '',
    `## ${r.title}`,
    '',
    r.subtitle,
    '',
    r.explanation,
    '',
    `## ${r.timelineTitle}`,
    '',
    r.timelineSubtitle,
    '',
    ...r.milestones.map((m) => `${m.number === '…' ? '-' : `${Number(m.number)}.`} **${m.phase} — ${m.title}.** ${m.description}`),
    '',
    `## ${news.title}`,
    '',
    ...news.items.flatMap((item) => [
      `### ${item.date.replace(/\./g, '-')} — ${item.title}`,
      '',
      item.description,
      ...(item.link ? ['', `[${item.linkText}](${item.link})`] : []),
      '',
    ]),
    `## ${r.devlogTitle}`,
    '',
    ...r.entries.flatMap((e) => [`### ${e.date}`, '', `- Problem: ${e.problem}`, `- Change: ${e.fix}`, '']),
  ];
  return lines.join('\n');
}

const twins = [
  {
    url: '/index.md',
    canonical: `${SITE_ORIGIN}/`,
    title: routeMeta.home.title,
    source: 'README.md',
  },
  {
    url: '/index.vi.md',
    canonical: `${SITE_ORIGIN}/`,
    title: 'Research Kit — README (Tiếng Việt)',
    source: 'README.vi.md',
  },
  {
    url: '/docs.md',
    canonical: `${SITE_ORIGIN}/docs`,
    title: routeMeta.docs.title,
    source: 'documents/guide.md',
  },
  {
    url: '/docs.vi.md',
    canonical: `${SITE_ORIGIN}/docs`,
    title: 'Tài liệu — Cẩm nang Research Kit (Tiếng Việt)',
    source: 'documents/guide.vi.md',
  },
  {
    url: '/roadmap.md',
    canonical: `${SITE_ORIGIN}/roadmap`,
    title: routeMeta.roadmap.title,
    body: roadmapMarkdown(),
    updated: lastUpdated('web/src/data/content.js'),
  },
];

for (const twin of twins) {
  const body = twin.body ?? absolutizeLinks(readFileSync(join(repoDir, twin.source), 'utf8'), twin.source);
  twin.text = withHeader(body, {
    title: twin.title,
    canonical: twin.canonical,
    updated: twin.updated ?? lastUpdated(twin.source),
  });
  writeFileSync(join(outDir, twin.url.slice(1)), twin.text);
}

// ---------------------------------------------------------------- route HTML
const template = readFileSync(join(outDir, 'index.html'), 'utf8');

function setMeta(html, attr, key, value) {
  const re = new RegExp(`(<meta ${attr}="${key}" content=")[^"]*(")`);
  if (!re.test(html)) throw new Error(`prerender: <meta ${attr}="${key}"> not found in index.html`);
  return html.replace(re, `$1${escapeAttr(value)}$2`);
}

for (const meta of Object.values(routeMeta)) {
  const url = `${SITE_ORIGIN}${meta.path}`;
  let html = template
    .replace(/<title>[^<]*<\/title>/, `<title>${escapeAttr(meta.title)}</title>`)
    .replace(/(<link rel="canonical" href=")[^"]*(")/, `$1${url}$2`)
    .replace(
      '<!-- markdown-alternate -->',
      `<link rel="alternate" type="text/markdown" href="${meta.markdown}" title="${escapeAttr(meta.title)} (Markdown)" />`
    );
  html = setMeta(html, 'name', 'description', meta.description);
  html = setMeta(html, 'property', 'og:url', url);
  html = setMeta(html, 'property', 'og:title', meta.title);
  html = setMeta(html, 'property', 'og:description', meta.description);
  html = setMeta(html, 'name', 'twitter:title', meta.title);
  html = setMeta(html, 'name', 'twitter:description', meta.description);

  const appHtml = render(meta.path);
  if (!html.includes('<div id="root"></div>')) throw new Error('prerender: empty #root not found');
  html = html.replace('<div id="root"></div>', `<div id="root">${appHtml}</div>`);
  writeFileSync(join(outDir, meta.html), html);
  console.log(`prerendered ${meta.path} -> ${meta.html} (${appHtml.length} chars)`);
}

// ---------------------------------------------------------------- robots + sitemap
const pageSources = {
  home: ['README.md', 'web/src/data/content.js'],
  docs: ['documents/guide.md', 'web/src/data/docsContent.js'],
  roadmap: ['web/src/data/content.js'],
};

writeFileSync(
  join(outDir, 'sitemap.xml'),
  `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${Object.entries(routeMeta)
    .map(
      ([page, meta]) =>
        `  <url><loc>${SITE_ORIGIN}${meta.path}</loc><lastmod>${lastUpdated(...pageSources[page])}</lastmod></url>`
    )
    .join('\n')}\n</urlset>\n`
);

writeFileSync(
  join(outDir, 'robots.txt'),
  `# Search engines and AI answer engines may crawl and cite every public page.\nUser-agent: *\nAllow: /\n\nSitemap: ${SITE_ORIGIN}/sitemap.xml\n`
);

// ---------------------------------------------------------------- llms.txt + llms-full.txt
const llms = [
  `# ${SITE_NAME}`,
  '',
  `> ${routeMeta.home.description}`,
  '',
  `Research Kit is an Apache-2.0 suite of procedural skills (SKILL.md files) for AI coding agents. Six core skills follow the paper lifecycle (rk-survey, rk-idea, rk-method, rk-data, rk-write, rk-report) and five modules extend it (rk-ai, rk-quantum, rk-quantum-network, rk-academic-visualize, rk-explain). Install with \`npx skills add vinhnt21/research-kit\`. Source: ${REPO_URL}`,
  '',
  '## Docs',
  '',
  ...['home', 'docs', 'roadmap'].map(
    (page) => `- [${routeMeta[page].title}](${SITE_ORIGIN}${routeMeta[page].markdown}): ${routeMeta[page].llmsNote}`
  ),
  '',
  '## Optional',
  '',
  `- [README (Tiếng Việt)](${SITE_ORIGIN}/index.vi.md): Vietnamese overview.`,
  `- [Cẩm nang (Tiếng Việt)](${SITE_ORIGIN}/docs.vi.md): Vietnamese handbook.`,
  `- [Full text](${SITE_ORIGIN}/llms-full.txt): every English page above in one file.`,
  '',
].join('\n');
writeFileSync(join(outDir, 'llms.txt'), llms);

writeFileSync(
  join(outDir, 'llms-full.txt'),
  `# ${SITE_NAME}\n\n> ${routeMeta.home.description}\n\n` +
    ['/index.md', '/docs.md', '/roadmap.md']
      .map((url) => twins.find((t) => t.url === url).text)
      .join('\n\n---\n\n')
);

rmSync(ssrDir, { recursive: true, force: true });
console.log('wrote robots.txt, sitemap.xml, llms.txt, llms-full.txt and markdown twins');
