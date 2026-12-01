import { screen } from '@testing-library/react';
import { App } from './App';
import { mockFetch, renderWithProviders } from './test-utils';

afterEach(() => vi.unstubAllGlobals());

test('the start page shows it reached the service', async () => {
  const calls = mockFetch({ service: 'search-eval', version: '0.1.0' });
  renderWithProviders(<App />);
  expect(await screen.findByText('Connected to search-eval 0.1.0')).toBeInTheDocument();
  expect(calls).toEqual(['/api/config']);
});

test('the start page says so when the service is unreachable', async () => {
  mockFetch({ error: 'Database unavailable.' }, 503);
  renderWithProviders(<App />);
  expect(await screen.findByText(/Can't reach the service: Database unavailable\./)).toBeInTheDocument();
});

test('an unknown page offers a way back', async () => {
  mockFetch({ service: 'search-eval', version: '0.1.0' });
  renderWithProviders(<App />, { route: '/nowhere' });
  expect(screen.getByText('Page not found')).toBeInTheDocument();
  expect(screen.getByRole('link', { name: 'Go to the start page' })).toBeInTheDocument();
});
