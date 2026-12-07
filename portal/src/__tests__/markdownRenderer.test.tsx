import { render, screen } from '@testing-library/react';
import { MarkdownRenderer } from '../utils/markdownRenderer';

describe('MarkdownRenderer Component Tests', () => {
  test('renders markdown headings with ids', () => {
    const md = '# Main Heading\n## Section 2\n### Sub Section';
    render(<MarkdownRenderer content={md} />);
    expect(screen.getByText('Main Heading')).toBeInTheDocument();
    expect(screen.getByText('Section 2')).toBeInTheDocument();
    expect(screen.getByText('Sub Section')).toBeInTheDocument();
  });

  test('renders callout alerts properly', () => {
    const md = '> [!NOTE]\n> This is an important system architecture note.';
    render(<MarkdownRenderer content={md} />);
    expect(screen.getByText('NOTE')).toBeInTheDocument();
    expect(screen.getByText('This is an important system architecture note.')).toBeInTheDocument();
  });

  test('renders code block with language label and copy button', () => {
    const md = '```python\ndef ultron_reason():\n    return True\n```';
    render(<MarkdownRenderer content={md} />);
    expect(screen.getByText('python')).toBeInTheDocument();
    expect(screen.getByText('Copy')).toBeInTheDocument();
    expect(screen.getByText(/def ultron_reason/)).toBeInTheDocument();
  });

  test('renders markdown table with headers and data', () => {
    const md = '| Frontier | TRL | Year |\n|---|---|---|\n| Ultron 2.0 | TRL 6 | 2026 |\n| Fusion HTS | TRL 7 | 2026 |';
    render(<MarkdownRenderer content={md} />);
    expect(screen.getByText('Frontier')).toBeInTheDocument();
    expect(screen.getByText('Ultron 2.0')).toBeInTheDocument();
    expect(screen.getByText('TRL 6')).toBeInTheDocument();
    expect(screen.getByText('Fusion HTS')).toBeInTheDocument();
  });

  test('renders loading skeleton gracefully when content is empty or undefined', () => {
    const { container } = render(<MarkdownRenderer content="" />);
    expect(container.querySelector('.animate-pulse')).toBeInTheDocument();
  });

  test('transforms REPORT_X references into clickable buttons', () => {
    const clickSpy = jest.fn();
    render(<MarkdownRenderer content="See REPORT_105 for details." onReportClick={clickSpy} />);
    const badge = screen.getByText('REPORT #105');
    expect(badge).toBeInTheDocument();
    badge.click();
    expect(clickSpy).toHaveBeenCalledWith('REPORT_105');
  });
});
