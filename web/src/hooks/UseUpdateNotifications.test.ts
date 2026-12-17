import {renderHook, act, waitFor} from '@testing-library/react';
import React from 'react';
import {QueryClientProvider} from '@tanstack/react-query';
import {createTestQueryClient} from 'src/test-utils';
import {UIProvider, useUI} from 'src/contexts/UIContext';
import {useUpdateNotifications} from './UseUpdateNotifications';
import {
  createNotification,
  bulkDeleteNotifications,
  testNotification,
  bulkEnableNotifications,
} from 'src/resources/NotificationResource';

vi.mock('src/resources/NotificationResource', () => ({
  createNotification: vi.fn(),
  bulkDeleteNotifications: vi.fn(),
  testNotification: vi.fn(),
  bulkEnableNotifications: vi.fn(),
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

describe('useUpdateNotifications', () => {
  beforeEach(() => {
    localStorage.clear();
    vi.clearAllMocks();
  });

  it('creates a notification and fires success', async () => {
    vi.mocked(createNotification).mockResolvedValueOnce(undefined);
    const {result} = renderHook(
      () => useUpdateNotifications('myorg', 'myrepo'),
      {wrapper},
    );
    const notification = {
      event: 'repo_push',
      method: 'email',
      config: {},
    } as any;
    act(() => {
      result.current.create(notification);
    });
    await waitFor(() =>
      expect(result.current.successCreatingNotification).toBe(true),
    );
    expect(createNotification).toHaveBeenCalledWith(
      'myorg',
      'myrepo',
      notification,
    );
  });

  it('deletes notifications by uuid', async () => {
    vi.mocked(bulkDeleteNotifications).mockResolvedValueOnce(undefined);
    const {result} = renderHook(
      () => useUpdateNotifications('myorg', 'myrepo'),
      {wrapper},
    );
    act(() => {
      result.current.deleteNotifications('uuid-1');
    });
    await waitFor(() =>
      expect(result.current.successDeletingNotification).toBe(true),
    );
    expect(bulkDeleteNotifications).toHaveBeenCalledWith('myorg', 'myrepo', [
      'uuid-1',
    ]);
  });

  it('enables notifications by uuid', async () => {
    vi.mocked(bulkEnableNotifications).mockResolvedValueOnce(undefined);
    const {result} = renderHook(
      () => useUpdateNotifications('myorg', 'myrepo'),
      {wrapper},
    );
    act(() => {
      result.current.enableNotifications(['uuid-1', 'uuid-2']);
    });
    await waitFor(() =>
      expect(result.current.successEnablingNotification).toBe(true),
    );
    expect(bulkEnableNotifications).toHaveBeenCalledWith('myorg', 'myrepo', [
      'uuid-1',
      'uuid-2',
    ]);
  });

  it('tests a notification and fires success', async () => {
    vi.mocked(testNotification).mockResolvedValueOnce(undefined);
    const {result} = renderHook(
      () => useUpdateNotifications('myorg', 'myrepo'),
      {wrapper},
    );
    act(() => {
      result.current.test('uuid-1');
    });
    await waitFor(() =>
      expect(result.current.successTestingNotification).toBe(true),
    );
    expect(testNotification).toHaveBeenCalledWith('myorg', 'myrepo', 'uuid-1');
  });

  it('test mutation reports error on failure', async () => {
    vi.mocked(testNotification).mockRejectedValueOnce(new Error('Test failed'));
    const {result} = renderHook(
      () => useUpdateNotifications('myorg', 'myrepo'),
      {wrapper},
    );
    act(() => {
      result.current.test('uuid-1');
    });
    await waitFor(() =>
      expect(result.current.errorTestingNotification).toBe(true),
    );
  });

  describe('outcome alerts', () => {
    const setup = (options?: {reportOutcomes?: boolean}) =>
      renderHook(
        () => ({
          notifications: useUpdateNotifications('myorg', 'myrepo', options),
          ui: useUI(),
        }),
        {wrapper},
      );

    it('raises no alerts by default, so bulk actions keep their own reporting', async () => {
      vi.mocked(bulkDeleteNotifications).mockResolvedValue(undefined);
      vi.mocked(bulkEnableNotifications).mockResolvedValue(undefined);
      const {result} = setup();

      act(() => result.current.notifications.deleteNotifications(['a', 'b']));
      await waitFor(() =>
        expect(result.current.notifications.successDeletingNotification).toBe(
          true,
        ),
      );
      act(() => result.current.notifications.enableNotifications(['a', 'b']));
      await waitFor(() =>
        expect(result.current.notifications.successEnablingNotification).toBe(
          true,
        ),
      );

      expect(result.current.ui.alerts).toHaveLength(0);
    });

    it('raises one alert per delete/enable outcome when reportOutcomes is set', async () => {
      vi.mocked(bulkDeleteNotifications).mockResolvedValue(undefined);
      vi.mocked(bulkEnableNotifications).mockRejectedValue(new Error('nope'));
      const {result} = setup({reportOutcomes: true});

      act(() => result.current.notifications.deleteNotifications('a'));
      await waitFor(() => expect(result.current.ui.alerts).toHaveLength(1));
      expect(result.current.ui.alerts[0].title).toBe('Notification deleted');

      act(() => result.current.notifications.enableNotifications('a'));
      await waitFor(() => expect(result.current.ui.alerts).toHaveLength(2));
      expect(result.current.ui.alerts[1].title).toBe(
        'Failed to enable notification',
      );
    });

    describe('creating a notification', () => {
      const notification = {
        event: 'repo_push',
        method: 'email',
        config: {},
        eventConfig: {},
      } as any;

      it('raises no alert by default', async () => {
        vi.mocked(createNotification).mockResolvedValue(undefined);
        const {result} = setup();

        act(() => result.current.notifications.create(notification));
        await waitFor(() =>
          expect(result.current.notifications.successCreatingNotification).toBe(
            true,
          ),
        );

        expect(result.current.ui.alerts).toHaveLength(0);
      });

      it('confirms a created notification when reportOutcomes is set', async () => {
        vi.mocked(createNotification).mockResolvedValue(undefined);
        const {result} = setup({reportOutcomes: true});

        act(() => result.current.notifications.create(notification));

        await waitFor(() => expect(result.current.ui.alerts).toHaveLength(1));
        expect(result.current.ui.alerts[0].title).toBe('Notification created');
      });

      it('raises no alert on failure: the create form shows it inline', async () => {
        vi.mocked(createNotification).mockRejectedValue(new Error('nope'));
        const {result} = setup({reportOutcomes: true});

        act(() => result.current.notifications.create(notification));
        await waitFor(() =>
          expect(result.current.notifications.errorCreatingNotification).toBe(
            'Unable to create notification',
          ),
        );

        expect(result.current.ui.alerts).toHaveLength(0);
      });
    });
  });
});
