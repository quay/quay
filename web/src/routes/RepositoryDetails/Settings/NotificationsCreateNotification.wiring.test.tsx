import {render} from 'src/test-utils';
import {NotificationEvent} from 'src/hooks/UseEvents';
import {NotificationMethod} from 'src/hooks/UseNotificationMethods';
import {
  NotificationEventType,
  NotificationMethodType,
} from 'src/resources/NotificationResource';
import CreateEmailNotification from './NotificationsCreateNotificationEmail';
import CreateFlowdockNotification from './NotificationsCreateNotificationFlowdock';
import CreateHipchatNotification from './NotificationsCreateNotificationHipchat';
import CreateQuayNotification from './NotificationsCreateNotificationQuay';
import CreateSlackNotification from './NotificationsCreateNotificationSlack';
import CreateWebhookNotification from './NotificationsCreateNotificationWebhook';

// Each form closes the drawer as soon as the notification is created, so the
// confirmation has to come from the hook, which outlives the form. That only
// happens if the form opts in; this guards each of the six against dropping it.
const useUpdateNotificationsSpy = vi.hoisted(() => vi.fn());

vi.mock('src/hooks/UseUpdateNotifications', () => ({
  useUpdateNotifications: (...args: unknown[]) => {
    useUpdateNotificationsSpy(...args);
    return {
      create: vi.fn(),
      successCreatingNotification: false,
      errorCreatingNotification: null,
      resetCreatingNotification: vi.fn(),
    };
  },
}));

vi.mock('src/resources/AuthorizedEmailResource', () => ({
  fetchAuthorizedEmail: vi.fn(),
  sendAuthorizedEmail: vi.fn(),
}));
vi.mock('src/hooks/UseTeams', () => ({
  useFetchTeams: () => ({teams: []}),
}));
vi.mock('src/hooks/UseOrganizations', () => ({
  useOrganizations: () => ({usernames: []}),
}));
vi.mock('src/components/EntitySearch', () => ({default: () => null}));

const event: NotificationEvent = {
  type: NotificationEventType.repoPush,
  title: 'Push to Repository',
  icon: null,
  enabled: true,
};
const method: NotificationMethod = {
  type: NotificationMethodType.webhook,
  title: 'Notification',
  enabled: true,
};

const forms = [
  ['Email', CreateEmailNotification],
  ['Flowdock', CreateFlowdockNotification],
  ['Hipchat', CreateHipchatNotification],
  ['Quay', CreateQuayNotification],
  ['Slack', CreateSlackNotification],
  ['Webhook', CreateWebhookNotification],
] as const;

describe('create-notification forms report their outcome through the hook', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it.each(forms)('%s form opts in to reportOutcomes', (_name, Form) => {
    const props = {
      org: 'myorg',
      repo: 'myrepo',
      event,
      method,
      eventConfig: {},
      isValidateConfig: () => true,
      closeDrawer: vi.fn(),
      setError: vi.fn(),
      openCreateTeamModal: vi.fn(),
    };
    render(<Form {...props} />);

    expect(useUpdateNotificationsSpy).toHaveBeenCalledWith('myorg', 'myrepo', {
      reportOutcomes: true,
    });
  });
});
