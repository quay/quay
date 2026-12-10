import {render, screen} from 'src/test-utils';
import Alerts from 'src/routes/Alerts';
import NotificationsKebab from './NotificationsKebab';
import type {RepoNotification} from 'src/resources/NotificationResource';

const hook = vi.hoisted(() => ({state: {} as Record<string, unknown>}));
const resetDeletingNotification = vi.hoisted(() => vi.fn());
const resetEnablingNotification = vi.hoisted(() => vi.fn());

vi.mock('src/hooks/UseUpdateNotifications', () => ({
  useUpdateNotifications: () => ({
    deleteNotifications: vi.fn(),
    errorDeletingNotification: false,
    resetDeletingNotification,
    successDeletingNotification: false,
    test: vi.fn(),
    successTestingNotification: false,
    errorTestingNotification: false,
    resetTestingNotification: vi.fn(),
    enableNotifications: vi.fn(),
    errorEnablingNotification: false,
    resetEnablingNotification,
    successEnablingNotification: false,
    ...hook.state,
  }),
}));

const notification = {
  uuid: 'notification-1',
  title: 'Build webhook',
  number_of_failures: 0,
} as unknown as RepoNotification;

function renderKebab(state: Record<string, unknown>) {
  hook.state = state;
  render(
    <>
      <NotificationsKebab
        org="myorg"
        repo="myrepo"
        notification={notification}
      />
      <Alerts />
    </>,
  );
}

describe('NotificationsKebab toasts', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    hook.state = {};
  });

  it('confirms a deleted notification and clears the mutation state', () => {
    renderKebab({successDeletingNotification: true});

    expect(screen.getByText('Notification deleted')).toBeVisible();
    expect(resetDeletingNotification).toHaveBeenCalled();
  });

  it('reports a failed delete as a toast and clears the mutation state', () => {
    renderKebab({errorDeletingNotification: true});

    expect(screen.getByText('Failed to delete notification')).toBeVisible();
    expect(resetDeletingNotification).toHaveBeenCalled();
  });

  it('confirms an enabled notification and clears the mutation state', () => {
    renderKebab({successEnablingNotification: true});

    expect(screen.getByText('Notification enabled')).toBeVisible();
    expect(resetEnablingNotification).toHaveBeenCalled();
  });

  it('reports a failed enable as a toast and clears the mutation state', () => {
    renderKebab({errorEnablingNotification: true});

    expect(screen.getByText('Failed to enable notification')).toBeVisible();
    expect(resetEnablingNotification).toHaveBeenCalled();
  });

  it('shows no toast when nothing has happened', () => {
    renderKebab({});

    expect(screen.queryByText(/Notification (deleted|enabled)/)).toBeNull();
    expect(screen.queryByText(/Failed to (delete|enable)/)).toBeNull();
  });
});
