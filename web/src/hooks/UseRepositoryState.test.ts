import {renderHook, act, waitFor} from '@testing-library/react';
import React from 'react';
import {QueryClientProvider} from '@tanstack/react-query';
import {createTestQueryClient} from 'src/test-utils';
import {UIProvider} from 'src/contexts/UIContext';
import {useRepositoryState} from './UseRepositoryState';
import {setRepositoryState} from 'src/resources/RepositoryResource';

vi.mock('src/resources/RepositoryResource', () => ({
  setRepositoryState: vi.fn(),
  RepositoryState: {NORMAL: 'NORMAL', READONLY: 'READONLY', MIRROR: 'MIRROR'},
}));

/** React Query and UI (alerts) providers for the hook under test. */
function wrapper({children}: {children: React.ReactNode}) {
  const [queryClient] = React.useState(() => createTestQueryClient());
  return React.createElement(
    QueryClientProvider,
    {client: queryClient},
    React.createElement(UIProvider, null, children),
  );
}

describe('useRepositoryState', () => {
  beforeEach(() => {
    localStorage.clear();
    vi.clearAllMocks();
  });

  it('calls setRepositoryState on mutation', async () => {
    vi.mocked(setRepositoryState).mockResolvedValueOnce(undefined);
    const {result} = renderHook(
      () => useRepositoryState('myorg', 'myrepo', 'NORMAL' as any),
      {wrapper},
    );
    act(() => {
      result.current.setState('READONLY' as any);
    });
    await waitFor(() => expect(result.current.loading).toBe(false));
    expect(setRepositoryState).toHaveBeenCalledWith(
      'myorg',
      'myrepo',
      'READONLY',
    );
  });

  it('reports error on state change failure', async () => {
    vi.mocked(setRepositoryState).mockRejectedValueOnce(new Error('fail'));
    const {result} = renderHook(
      () => useRepositoryState('myorg', 'myrepo', 'NORMAL' as any),
      {wrapper},
    );
    act(() => {
      result.current.setState('READONLY' as any);
    });
    await waitFor(() => expect(result.current.error).toBe(true));
  });
});
