import {useState} from 'react';
import {act} from '@testing-library/react';
import {render, screen, userEvent} from 'src/test-utils';
import Alerts from 'src/routes/Alerts';
import NotificationsKebab from './NotificationsKebab';
import {
  bulkDeleteNotifications,
  bulkEnableNotifications,
} from 'src/resources/NotificationResource';
import type {RepoNotification} from 'src/resources/NotificationResource';

vi.mock('src/resources/NotificationResource', async (importOriginal) => ({
  ...(await importOriginal<
    typeof import('src/resources/NotificationResource')
  >()),
  bulkDeleteNotifications: vi.fn(),
  bulkEnableNotifications: vi.fn(),
  testNotification: vi.fn(),
  createNotification: vi.fn(),
}));

function deferred() {
  let resolve!: () => void;
  let reject!: (error: Error) => void;
  const promise = new Promise<void>((res, rej) => {
    resolve = res;
    reject = rej;
  });
  return {promise, resolve, reject};
}

const enabledNotification = {
  uuid: 'notification-1',
  title: 'Build webhook',
  number_of_failures: 0,
} as unknown as RepoNotification;

const disabledNotification = {
  ...enabledNotification,
  number_of_failures: 3,
} as unknown as RepoNotification;

// Mimics the notifications table: changing the page unmounts the row.
function Harness({notification}: {notification: RepoNotification}) {
  const [onThisPage, setOnThisPage] = useState(true);
  return (
    <>
      <button onClick={() => setOnThisPage(false)}>next page</button>
      {onThisPage && (
        <NotificationsKebab
          org="myorg"
          repo="myrepo"
          notification={notification}
        />
      )}
      <Alerts />
    </>
  );
}

async function chooseFromMenu(item: string) {
  await userEvent.click(screen.getByTestId('notification-1-toggle-kebab'));
  await userEvent.click(await screen.findByRole('menuitem', {name: item}));
}

describe('NotificationsKebab outcome toasts', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('confirms a deleted notification', async () => {
    vi.mocked(bulkDeleteNotifications).mockResolvedValue(undefined);
    render(<Harness notification={enabledNotification} />);
    await chooseFromMenu('Delete Notification');

    expect(bulkDeleteNotifications).toHaveBeenCalledWith('myorg', 'myrepo', [
      'notification-1',
    ]);
    expect(await screen.findByText('Notification deleted')).toBeVisible();
  });

  it('reports a failed delete', async () => {
    vi.mocked(bulkDeleteNotifications).mockRejectedValue(new Error('nope'));
    render(<Harness notification={enabledNotification} />);
    await chooseFromMenu('Delete Notification');

    expect(
      await screen.findByText('Failed to delete notification'),
    ).toBeVisible();
  });

  it('confirms an enabled notification', async () => {
    vi.mocked(bulkEnableNotifications).mockResolvedValue(undefined);
    render(<Harness notification={disabledNotification} />);
    await chooseFromMenu('Enable Notification');

    expect(await screen.findByText('Notification enabled')).toBeVisible();
  });

  it('reports a failed enable', async () => {
    vi.mocked(bulkEnableNotifications).mockRejectedValue(new Error('nope'));
    render(<Harness notification={disabledNotification} />);
    await chooseFromMenu('Enable Notification');

    expect(
      await screen.findByText('Failed to enable notification'),
    ).toBeVisible();
  });

  it('still confirms a delete after the row unmounts before the request finishes', async () => {
    const request = deferred();
    vi.mocked(bulkDeleteNotifications).mockReturnValue(request.promise);
    render(<Harness notification={enabledNotification} />);
    await chooseFromMenu('Delete Notification');

    await userEvent.click(screen.getByRole('button', {name: 'next page'}));
    expect(screen.queryByTestId('notification-1-toggle-kebab')).toBeNull();
    await act(async () => request.resolve());

    expect(await screen.findByText('Notification deleted')).toBeVisible();
  });

  it('still reports a failed enable after the row unmounts before the request finishes', async () => {
    const request = deferred();
    vi.mocked(bulkEnableNotifications).mockReturnValue(request.promise);
    render(<Harness notification={disabledNotification} />);
    await chooseFromMenu('Enable Notification');

    await userEvent.click(screen.getByRole('button', {name: 'next page'}));
    await act(async () => request.reject(new Error('nope')));

    expect(
      await screen.findByText('Failed to enable notification'),
    ).toBeVisible();
  });
});
