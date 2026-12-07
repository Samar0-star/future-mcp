import { render, screen, act } from '@testing-library/react';
import { AppProvider } from '../context/AppContext';
import { Header } from '../components/Header';
import { Sidebar } from '../components/Sidebar';
import { ReadingStatsView } from '../components/ReadingStatsView';

describe('UI Component Tests', () => {
  test('Header renders brand and navigation tabs', async () => {
    await act(async () => {
      render(
        <AppProvider>
          <Header />
        </AppProvider>
      );
    });

    expect(screen.getByText(/Future OS Reader/i)).toBeInTheDocument();
    expect(screen.getByText('Reports')).toBeInTheDocument();
    expect(screen.getByText('Radar')).toBeInTheDocument();
    expect(screen.getByText('Strategy')).toBeInTheDocument();
  });

  test('Sidebar renders status filter buttons and sort options', async () => {
    await act(async () => {
      render(
        <AppProvider>
          <Sidebar />
        </AppProvider>
      );
    });

    expect(screen.getByText('Filters & Domains')).toBeInTheDocument();
    expect(screen.getByText('Sort Order')).toBeInTheDocument();
    expect(screen.getByText('Starred')).toBeInTheDocument();
  });

  test('ReadingStatsView renders stats and progress metrics', async () => {
    await act(async () => {
      render(
        <AppProvider>
          <ReadingStatsView />
        </AppProvider>
      );
    });

    expect(screen.getByText('Reading & Ingestion Analytics')).toBeInTheDocument();
    expect(screen.getByText('Completed Reports')).toBeInTheDocument();
    expect(screen.getByText('Total Words Ingested')).toBeInTheDocument();
  });
});
