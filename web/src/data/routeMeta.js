// Single source for per-route metadata. Used by the client (document.title)
// and by scripts/prerender.mjs (static <head>, sitemap, llms.txt).
export const SITE_ORIGIN = 'https://research-kit.vinhnguyenthanh.com';
export const SITE_NAME = 'Research Kit';
export const REPO_URL = 'https://github.com/vinhnt21/research-kit';

export const routeMeta = {
  home: {
    path: '/',
    html: 'index.html',
    markdown: '/index.md',
    title: 'Research Kit — Lean, Rigorous Research Skills for AI Agents',
    description:
      'Ten open-source research skills for Cursor, Claude Code, Codex and Antigravity: source-checked surveys, locked methods, reproducible analysis and evidence-aligned writing, at under 0.50% context.',
    llmsNote: 'Overview, installation, research lifecycle and comparison with large skill collections.',
  },
  docs: {
    path: '/docs',
    html: 'docs.html',
    markdown: '/docs.md',
    title: 'Documentation — Research Kit Handbook',
    description:
      'Operational handbook for Research Kit: install and update, the six-stage research lifecycle, per-skill reference, multi-paper workflow, cheatsheets and anti-patterns.',
    llmsNote: 'Full operational handbook: install/update, per-skill reference, playbook, decision matrix and anti-patterns.',
  },
  roadmap: {
    path: '/roadmap',
    html: 'roadmap.html',
    markdown: '/roadmap.md',
    title: 'Roadmap & Changelog — Research Kit',
    description:
      'Why Research Kit keeps ten stage-based skills instead of a 150-skill catalog, its development milestones, and the dated changelog of the skill suite.',
    llmsNote: 'Design rationale, milestones and dated changelog of the skill suite.',
  },
};

export function pageFromPath(pathname) {
  const path = (pathname || '/').replace(/\/+$/, '').replace(/\.html$/, '');
  if (path === '/roadmap') return 'roadmap';
  if (path === '/docs') return 'docs';
  return 'home';
}
