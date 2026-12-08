import { renderToString } from 'react-dom/server';
import App from './App.jsx';

// Build-time only: renders one route to static HTML for crawlers and first paint.
export function render(pathname) {
  return renderToString(<App initialPath={pathname} />);
}
