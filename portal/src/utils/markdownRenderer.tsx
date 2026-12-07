import React, { useMemo, useEffect, useRef } from 'react';
import { marked } from 'marked';
import katex from 'katex';

export interface MarkdownRendererProps {
  content?: string;
  onReportClick?: (reportId: string) => void;
}

/**
 * Pre-processes LaTeX math expressions before passing to Markdown parser.
 */
function processMath(text: string): { processed: string; mathMap: Map<string, string> } {
  const mathMap = new Map<string, string>();
  let counter = 0;

  // 1. Display math: $$...$$
  let result = text.replace(/\$\$([\s\S]+?)\$\$/g, (_, expr) => {
    const key = `@@KATEX_DISPLAY_${counter++}@@`;
    try {
      const rendered = katex.renderToString(expr.trim(), {
        displayMode: true,
        throwOnError: false,
      });
      mathMap.set(key, `<div class="katex-display my-6 overflow-x-auto text-center">${rendered}</div>`);
    } catch {
      mathMap.set(key, `<div class="font-mono text-xs text-amber-400 bg-amber-950/20 p-2 rounded">$$${expr}$$</div>`);
    }
    return key;
  });

  // 2. Inline math: $...$
  result = result.replace(/(?<!\$)\$([^\$\n\r]+?)\$(?!\$)/g, (_, expr) => {
    const key = `@@KATEX_INLINE_${counter++}@@`;
    try {
      const rendered = katex.renderToString(expr.trim(), {
        displayMode: false,
        throwOnError: false,
      });
      mathMap.set(key, `<span class="katex-inline text-sky-400 font-serif mx-0.5">${rendered}</span>`);
    } catch {
      mathMap.set(key, `<span class="font-mono text-xs text-amber-400">$${expr}$</span>`);
    }
    return key;
  });

  return { processed: result, mathMap };
}

/**
 * Converts slug for headings to match table of contents anchors
 */
function slugify(text: string): string {
  return text
    .toLowerCase()
    .replace(/<[^>]+>/g, '')
    .replace(/[^\w\s-]/g, '')
    .replace(/\s+/g, '-')
    .replace(/-+/g, '-')
    .trim();
}

export const MarkdownRenderer: React.FC<MarkdownRendererProps> = ({ content, onReportClick }) => {
  const containerRef = useRef<HTMLDivElement>(null);

  const raw = content || '';

  const html = useMemo(() => {
    if (!raw.trim()) return '';

    try {
      // 1. Process math expressions
      const { processed, mathMap } = processMath(raw);

      // 2. Custom marked renderer for headings, code blocks, tables, and links
      const renderer = new marked.Renderer();

      // Headings with IDs for ScrollSpy
      renderer.heading = ({ tokens, depth }) => {
        const text = tokens.map((t) => t.raw).join('');
        const id = slugify(text);
        return `<h${depth} id="${id}" class="heading-anchor font-bold scroll-mt-24 group">${text}</h${depth}>`;
      };

      // Code blocks with copy button wrapper
      renderer.code = ({ text, lang }) => {
        const cleanLang = (lang || 'text').toLowerCase();
        const escaped = text
          .replace(/&/g, '&amp;')
          .replace(/</g, '&lt;')
          .replace(/>/g, '&gt;');
        return `
          <div class="code-block-wrapper relative my-5 rounded-xl border border-slate-700/60 bg-[#0c1017] font-mono text-xs sm:text-sm overflow-hidden shadow-lg">
            <div class="flex items-center justify-between px-4 py-2 bg-[#141a24] border-b border-slate-800 text-xs text-slate-400 select-none">
              <span class="font-semibold uppercase tracking-wider text-slate-300">${cleanLang}</span>
              <button class="copy-code-btn flex items-center gap-1 px-2.5 py-1 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 hover:text-white transition-colors" data-code="${encodeURIComponent(text)}">
                <span>Copy</span>
              </button>
            </div>
            <pre class="p-4 overflow-x-auto text-emerald-300 leading-relaxed font-mono"><code>${escaped}</code></pre>
          </div>
        `;
      };

      // Clean styled tables
      renderer.table = (token) => {
        let headerHtml = '';
        if (token.header) {
          const cells = token.header.map((cell) => `<th class="p-3 text-left font-semibold text-slate-200 border-b border-slate-700 bg-slate-800/60">${cell.text}</th>`).join('');
          headerHtml = `<thead><tr>${cells}</tr></thead>`;
        }
        let rowsHtml = '';
        if (token.rows) {
          rowsHtml = token.rows.map((row, idx) => {
            const cells = row.map((cell) => `<td class="p-3 border-b border-slate-800/80 text-slate-300">${cell.text}</td>`).join('');
            const bgClass = idx % 2 === 0 ? 'bg-slate-900/30' : 'bg-slate-900/10';
            return `<tr class="${bgClass} hover:bg-slate-800/30 transition-colors">${cells}</tr>`;
          }).join('');
        }
        return `
          <div class="my-6 overflow-x-auto rounded-xl border border-slate-800 shadow-md">
            <table class="w-full border-collapse text-xs sm:text-sm text-left">${headerHtml}<tbody>${rowsHtml}</tbody></table>
          </div>
        `;
      };

      // Custom image renderer with automatic local path rewriting for mega synthesis and reports images
      renderer.image = ({ href, text, title }) => {
        let src = href || '';
        if (src.includes('mega_synthesis/images/')) {
          const parts = src.split('mega_synthesis/images/');
          src = `/images/${parts[parts.length - 1]}`;
        } else if (src.includes('reports/images/')) {
          const parts = src.split('reports/images/');
          src = `/reports/images/${parts[parts.length - 1]}`;
        }
        return `
          <figure class="my-8 rounded-2xl overflow-hidden border border-slate-800 bg-slate-900/60 shadow-xl max-w-full">
            <div class="overflow-hidden bg-slate-950 flex items-center justify-center p-2">
              <img src="${src}" alt="${text || ''}" title="${title || ''}" class="w-full max-h-[720px] object-contain rounded-xl hover:scale-[1.01] transition-transform duration-300" loading="lazy" />
            </div>
            ${text ? `<figcaption class="py-2.5 px-4 text-center text-xs font-mono text-slate-400 bg-slate-900/90 border-t border-slate-800">${text}</figcaption>` : ''}
          </figure>
        `;
      };

      // Links: detect internal report links
      renderer.link = ({ href, text }) => {
        const megaMatch = text.match(/MEGA[-_\s]?(\d+)/i) || (href && href.match(/0(\d)_/));
        if (megaMatch) {
          const num = megaMatch[1].padStart(2, '0');
          const megaIds: Record<string, string> = {
            '01': '01_COMPUTE_ENERGY_AND_PHYSICAL_INFRASTRUCTURE',
            '02': '02_AI_AGENTS_ALIGNMENT_AND_CRYPTOGRAPHIC_RAILS',
            '03': '03_BIOLOGY_NEUROTECH_ROBOTICS_AND_NANOTECH',
            '04': '04_SPACE_DEFENSE_GEOPOLITICS_AND_MACRO_ECONOMICS',
            '05': '05_CROSS_DOMAIN_MASTER_SYNTHESIS_AND_PROBABILITY_ATLAS',
          };
          const targetId = megaIds[num];
          if (targetId) {
            return `<button type="button" class="report-badge-link inline-flex items-center text-xs font-semibold px-2 py-0.5 rounded bg-amber-500/20 text-amber-300 hover:bg-amber-500/30 border border-amber-500/40 transition-colors mx-0.5 cursor-pointer" data-report-id="${targetId}">${text}</button>`;
          }
        }
        const reportMatch = text.match(/REPORT[_\s]?(\d+)/i) || (href && href.match(/REPORT[_\s]?(\d+)/i));
        if (reportMatch) {
          const num = reportMatch[1];
          return `<button type="button" class="report-badge-link inline-flex items-center text-xs font-semibold px-2 py-0.5 rounded bg-sky-500/20 text-sky-300 hover:bg-sky-500/30 border border-sky-500/30 transition-colors mx-0.5 cursor-pointer" data-report-id="REPORT_${num}">${text}</button>`;
        }
        return `<a href="${href}" target="_blank" rel="noopener noreferrer" class="text-sky-400 hover:text-sky-300 underline underline-offset-2 transition-colors">${text}</a>`;
      };

      marked.setOptions({
        gfm: true,
        breaks: false,
        renderer,
      });

      let parsed = marked.parse(processed) as string;

      // 3. Restore KaTeX formulas
      for (const [key, rendered] of mathMap.entries()) {
        parsed = parsed.replace(key, rendered);
      }

      // 4. Transform GitHub-style blockquote alerts
      parsed = parsed.replace(
        /<blockquote>\s*<p>\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]([\s\S]*?)<\/blockquote>/gi,
        (_, type, inner) => {
          const t = type.toUpperCase();
          const border =
            t === 'NOTE'
              ? 'border-sky-500 bg-sky-950/20 text-sky-200'
              : t === 'TIP'
              ? 'border-emerald-500 bg-emerald-950/20 text-emerald-200'
              : t === 'WARNING' || t === 'CAUTION'
              ? 'border-amber-500 bg-amber-950/20 text-amber-200'
              : 'border-indigo-500 bg-indigo-950/20 text-indigo-200';
          return `<div class="my-5 p-4 rounded-xl border-l-4 ${border} shadow-sm"><strong class="text-xs font-mono uppercase tracking-wider block mb-1.5 font-bold">${t}</strong><div class="text-xs sm:text-sm leading-relaxed">${inner}</div></div>`;
        }
      );

      // 5. Transform standalone REPORT_X mentions into clickable buttons
      parsed = parsed.replace(/(?<![="'>/])\bREPORT_(\d+)\b/g, (_, num) => {
        return `<button type="button" class="report-badge-link inline-flex items-center text-xs font-mono font-bold px-1.5 py-0.5 rounded bg-sky-500/15 text-sky-400 hover:bg-sky-500/25 border border-sky-500/30 transition-colors mx-0.5 cursor-pointer" data-report-id="REPORT_${num}">REPORT #${num}</button>`;
      });

      // 6. Transform [R18, R41] citations from mega synthesis into clickable report buttons
      parsed = parsed.replace(/\[R(\d+)\]/g, (_, num) => {
        return `<button type="button" class="report-badge-link inline-flex items-center text-[11px] font-mono font-semibold px-1 py-0.2 rounded bg-sky-500/15 text-sky-300 hover:bg-sky-500/30 border border-sky-500/30 transition-colors mx-0.5 cursor-pointer" data-report-id="REPORT_${num}">[R${num}]</button>`;
      });

      return parsed;
    } catch (err) {
      console.error('Markdown parse error:', err);
      return `<pre class="p-4 bg-slate-900 text-slate-300 text-xs overflow-x-auto rounded">${raw}</pre>`;
    }
  }, [raw]);

  // Handle delegated click events for copy buttons & internal report links
  useEffect(() => {
    const el = containerRef.current;
    if (!el) return;

    const handleClick = (e: MouseEvent) => {
      const target = e.target as HTMLElement;

      // Copy code button
      const copyBtn = target.closest('.copy-code-btn') as HTMLButtonElement | null;
      if (copyBtn) {
        const code = decodeURIComponent(copyBtn.getAttribute('data-code') || '');
        if (code && navigator.clipboard) {
          navigator.clipboard.writeText(code);
          const original = copyBtn.innerHTML;
          copyBtn.innerHTML = '<span class="text-emerald-400 font-semibold">Copied!</span>';
          setTimeout(() => {
            copyBtn.innerHTML = original;
          }, 2000);
        }
        return;
      }

      // Internal report link badge
      const reportBtn = target.closest('.report-badge-link') as HTMLElement | null;
      if (reportBtn && onReportClick) {
        const reportId = reportBtn.getAttribute('data-report-id');
        if (reportId) {
          onReportClick(reportId);
        }
      }
    };

    el.addEventListener('click', handleClick);
    return () => el.removeEventListener('click', handleClick);
  }, [onReportClick, html]);

  if (!raw.trim()) {
    return (
      <div className="space-y-4 py-8 animate-pulse">
        <div className="h-7 bg-slate-800 rounded-lg w-3/4"></div>
        <div className="h-4 bg-slate-800/60 rounded w-full"></div>
        <div className="h-4 bg-slate-800/60 rounded w-5/6"></div>
        <div className="h-4 bg-slate-800/60 rounded w-4/6"></div>
        <div className="h-40 bg-slate-800/40 rounded-xl w-full my-6"></div>
        <div className="h-4 bg-slate-800/60 rounded w-full"></div>
        <div className="h-4 bg-slate-800/60 rounded w-2/3"></div>
      </div>
    );
  }

  return (
    <div
      ref={containerRef}
      className="markdown-body prose prose-invert max-w-none text-slate-200 leading-relaxed"
      dangerouslySetInnerHTML={{ __html: html }}
    />
  );
};
