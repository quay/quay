import {renderHook, act, waitFor} from '@testing-library/react';
import React from 'react';
import {QueryClientProvider} from '@tanstack/react-query';
import {createTestQueryClient} from 'src/test-utils';
import {UIProvider, useUI} from 'src/contexts/UIContext';
import {useUpdateRepositoryPermissions} from './UseUpdateRepositoryPermissions';
import {
  bulkDeleteRepoPermissions,
  bulkSetRepoPermissions,
} from 'src/resources/RepositoryResource';

vi.mock('src/resources/RepositoryResource', () => ({
  bulkDeleteRepoPermissions: vi.fn(),
  bulkSetRepoPermissions: vi.fn(),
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

describe('useUpdateRepositoryPermissions', () => {
  beforeEach(() => {
    localStorage.clear();
    vi.clearAllMocks();
  });

  it('calls bulkSetRepoPermissions and reports success', async () => {
    vi.mocked(bulkSetRepoPermissions).mockResolvedValueOnce(undefined);
    const {result} = renderHook(
      () => useUpdateRepositoryPermissions('myorg', 'myrepo'),
      {wrapper},
    );
    const members = [
      {org: 'myorg', repo: 'myrepo', name: 'alice', type: 'user', role: 'read'},
    ];
    act(() => {
      result.current.setPermissions({
        members: members as any,
        newRole: 'write' as any,
      });
    });
    await waitFor(() =>
      expect(result.current.successSetPermissions).toBe(true),
    );
    expect(bulkSetRepoPermissions).toHaveBeenCalledWith(members, 'write');
  });

  it('calls bulkDeleteRepoPermissions and reports success', async () => {
    vi.mocked(bulkDeleteRepoPermissions).mockResolvedValueOnce(undefined);
    const {result} = renderHook(
      () => useUpdateRepositoryPermissions('myorg', 'myrepo'),
      {wrapper},
    );
    const members = [
      {org: 'myorg', repo: 'myrepo', name: 'alice', type: 'user', role: 'read'},
    ];
    act(() => {
      result.current.deletePermissions(members as any);
    });
    await waitFor(() =>
      expect(result.current.successDeletePermissions).toBe(true),
    );
    expect(bulkDeleteRepoPermissions).toHaveBeenCalledWith(members);
  });

  describe('outcome alerts', () => {
    const member = {
      org: 'myorg',
      repo: 'myrepo',
      name: 'alice',
      type: 'user',
      role: 'read',
    } as any;

    const setup = (options?: {reportOutcomes?: boolean}) =>
      renderHook(
        () => ({
          permissions: useUpdateRepositoryPermissions(
            'myorg',
            'myrepo',
            options,
          ),
          ui: useUI(),
        }),
        {wrapper},
      );

    it('raises no alert by default, so role changes are not announced', async () => {
      vi.mocked(bulkSetRepoPermissions).mockResolvedValue(undefined);
      const {result} = setup();

      act(() =>
        result.current.permissions.setPermissions({
          members: member,
          newRole: 'write' as any,
        }),
      );
      await waitFor(() =>
        expect(result.current.permissions.successSetPermissions).toBe(true),
      );

      expect(result.current.ui.alerts).toHaveLength(0);
    });

    it('raises one alert naming the member when reportOutcomes is set', async () => {
      vi.mocked(bulkSetRepoPermissions).mockResolvedValue(undefined);
      const {result} = setup({reportOutcomes: true});

      act(() =>
        result.current.permissions.setPermissions({
          members: member,
          newRole: 'write' as any,
        }),
      );

      await waitFor(() => expect(result.current.ui.alerts).toHaveLength(1));
      expect(result.current.ui.alerts[0].title).toBe(
        'Permission added for alice',
      );
    });

    it('raises no alert on failure: the add form shows it inline', async () => {
      vi.mocked(bulkSetRepoPermissions).mockRejectedValue(new Error('nope'));
      const {result} = setup({reportOutcomes: true});

      act(() =>
        result.current.permissions.setPermissions({
          members: member,
          newRole: 'write' as any,
        }),
      );
      await waitFor(() =>
        expect(result.current.permissions.errorSetPermissions).toBe(true),
      );

      expect(result.current.ui.alerts).toHaveLength(0);
    });

    it('does not announce permission deletes, even when opted in', async () => {
      vi.mocked(bulkDeleteRepoPermissions).mockResolvedValue(undefined);
      const {result} = setup({reportOutcomes: true});

      act(() => result.current.permissions.deletePermissions(member));
      await waitFor(() =>
        expect(result.current.permissions.successDeletePermissions).toBe(true),
      );

      expect(result.current.ui.alerts).toHaveLength(0);
    });
  });
});
