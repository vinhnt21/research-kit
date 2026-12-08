import { useState } from 'react';
import { Copy, Check, FileText, Link2, Sparkles, ChevronDown } from 'lucide-react';
import { SITE_ORIGIN } from '../data/routeMeta';

const labels = {
  en: {
    group: 'Page actions',
    copyPage: 'Copy page as Markdown',
    copied: 'Markdown copied to clipboard',
    copyFailed: 'Copy failed — open the Markdown view instead',
    viewMd: 'View as Markdown',
    copyUrl: 'Copy link',
    urlCopied: 'Link copied',
    askAi: 'Ask AI about this page',
    openIn: 'Open in',
    prompt: (url) => `Read ${url} and help me apply it to my research project.`,
  },
  vi: {
    group: 'Thao tác với trang',
    copyPage: 'Sao chép trang (Markdown)',
    copied: 'Đã sao chép Markdown',
    copyFailed: 'Không sao chép được — hãy mở bản Markdown',
    viewMd: 'Xem bản Markdown',
    copyUrl: 'Sao chép liên kết',
    urlCopied: 'Đã sao chép liên kết',
    askAi: 'Hỏi AI về trang này',
    openIn: 'Mở trong',
    prompt: (url) => `Đọc ${url} và giúp tôi áp dụng vào dự án nghiên cứu của tôi.`,
  },
};

const assistants = [
  { name: 'ChatGPT', href: (q) => `https://chatgpt.com/?hints=search&prompt=${encodeURIComponent(q)}` },
  { name: 'Claude', href: (q) => `https://claude.ai/new?q=${encodeURIComponent(q)}` },
  { name: 'Perplexity', href: (q) => `https://www.perplexity.ai/search?q=${encodeURIComponent(q)}` },
];

// Hands a public page to a person or an agent: only the public URL and its
// public Markdown twin ever leave the page.
export default function PageActions({ lang = 'vi', path, markdownPath }) {
  const l = labels[lang] || labels.en;
  const [status, setStatus] = useState('');
  const [copiedKey, setCopiedKey] = useState(null);
  const pageUrl = `${SITE_ORIGIN}${path}`;
  const mdUrl = `${SITE_ORIGIN}${markdownPath}`;

  const flash = (key, message) => {
    setCopiedKey(key);
    setStatus(message);
    setTimeout(() => setCopiedKey(null), 2000);
  };

  const copyPage = async () => {
    // Start the clipboard write inside the click so Safari keeps the gesture.
    const text = fetch(markdownPath).then((r) => {
      if (!r.ok) throw new Error(`HTTP ${r.status}`);
      return r.text();
    });
    try {
      if (window.ClipboardItem && navigator.clipboard?.write) {
        await navigator.clipboard.write([
          new ClipboardItem({ 'text/plain': text.then((t) => new Blob([t], { type: 'text/plain' })) }),
        ]);
      } else {
        await navigator.clipboard.writeText(await text);
      }
      flash('page', l.copied);
    } catch {
      setStatus(l.copyFailed);
    }
  };

  const copyUrl = async () => {
    try {
      await navigator.clipboard.writeText(pageUrl);
      flash('url', l.urlCopied);
    } catch {
      setStatus(l.copyFailed);
    }
  };

  return (
    <div className="page-actions" role="group" aria-label={l.group}>
      <button type="button" className="page-action page-action--primary" onClick={copyPage}>
        {copiedKey === 'page' ? <Check size={14} aria-hidden="true" /> : <Copy size={14} aria-hidden="true" />}
        <span>{l.copyPage}</span>
      </button>
      <a className="page-action" href={markdownPath} target="_blank" rel="noopener noreferrer">
        <FileText size={14} aria-hidden="true" />
        <span>{l.viewMd}</span>
      </a>
      <details className="page-action-menu">
        <summary className="page-action">
          <Sparkles size={14} aria-hidden="true" />
          <span>{l.askAi}</span>
          <ChevronDown size={14} aria-hidden="true" className="page-action-caret" />
        </summary>
        <div className="page-action-list">
          {assistants.map((a) => (
            <a
              key={a.name}
              className="page-action-item"
              href={a.href(l.prompt(mdUrl))}
              target="_blank"
              rel="noopener noreferrer"
            >
              {l.openIn} {a.name}
            </a>
          ))}
        </div>
      </details>
      <button type="button" className="page-action" onClick={copyUrl}>
        {copiedKey === 'url' ? <Check size={14} aria-hidden="true" /> : <Link2 size={14} aria-hidden="true" />}
        <span>{l.copyUrl}</span>
      </button>
      <span className="visually-hidden" aria-live="polite">
        {status}
      </span>
    </div>
  );
}
