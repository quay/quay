import {act, render, screen} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import {MemoryRouter} from 'react-router-dom';
import PluginMainRoot from './PluginMain';

// Lets a test settle an alert after the page that started it has unmounted, as
// a hook-level mutation callback does.
const pending = vi.hoisted(() => ({settle: null as null | (() => void)}));

vi.mock('@redhat-cloud-services/frontend-components/useChrome', () => ({
  default: () => ({
    isProd: () => true,
    auth: {getToken: () => Promise.resolve('token')},
  }),
}));

vi.mock('src/hooks/UseQuayConfig', () => ({
  useQuayConfig: () => ({config: {}, features: {BILLING: true}}),
}));

vi.mock('src/hooks/UseCurrentUser', () => ({
  useCurrentUser: () => ({
    user: {username: 'admin', prompts: []},
    loading: false,
  }),
}));

vi.mock('src/components/modals/CreateNewUser', () => ({
  CreateNewUser: () => null,
}));
vi.mock('src/components/NewUserEmptyPage', () => ({default: () => null}));
vi.mock('src/components/SystemStatusBanner', () => ({default: () => null}));
vi.mock('src/components/errors/404', () => ({
  default: () => <div>not-found-page</div>,
}));

// Route components are lazy-loaded; replace them with identifiable stubs.
vi.mock('./OrganizationsList/OrganizationsList', () => ({
  default: () => <div>organizations-list</div>,
}));
vi.mock('./OrganizationsList/CreateOrganization', () => ({
  default: () => <div>create-organization</div>,
}));
vi.mock('./OrganizationsList/Organization/Organization', () => ({
  default: () => <div>organization-detail</div>,
}));
vi.mock('./RepositoryTagRouter', () => ({
  default: () => <div>repository-detail</div>,
}));
vi.mock('./RepositoriesList/RepositoriesList', () => ({
  default: () => <div>repositories-list</div>,
}));
vi.mock(
  './OrganizationsList/Organization/Tabs/TeamsAndMembership/TeamsView/ManageMembers/ManageMembersList',
  () => ({default: () => <div>manage-members</div>}),
);
vi.mock('./OverviewList/OverviewList', () => ({
  default: () => <div>overview-list</div>,
}));

// The invoices page renders no <Alerts /> of its own.
vi.mock(
  './OrganizationsList/Organization/Tabs/Settings/InvoiceList',
  async () => {
    const {Link} = await import('react-router-dom');
    return {
      InvoiceList: ({organizationName}: {organizationName: string}) => (
        <div>
          <div>invoice-list:{organizationName}</div>
          <Link to={`/organization/${organizationName}/plans`}>
            invoices-to-plans
          </Link>
        </div>
      ),
    };
  },
);
// Like the real SubscriptionList, this stub renders no <Alerts /> of its own: it
// only adds an alert to the shared UI state, as OrgSubscriptionModal does.
vi.mock(
  './OrganizationsList/Organization/Tabs/Settings/SubscriptionList',
  async () => {
    const {useUI, AlertVariant} = await import('src/contexts/UIContext');
    const {Link} = await import('react-router-dom');
    return {
      SubscriptionList: ({organizationName}: {organizationName: string}) => {
        const {addAlert} = useUI();
        return (
          <div>
            <div>subscription-list:{organizationName}</div>
            <button
              onClick={() =>
                addAlert({
                  variant: AlertVariant.Success,
                  title: 'Successfully attached subscription',
                })
              }
            >
              attach
            </button>
            <button
              onClick={() =>
                new Promise<void>((resolve) => {
                  pending.settle = resolve;
                }).then(() =>
                  addAlert({
                    variant: AlertVariant.Failure,
                    title: 'Late subscription failure',
                  }),
                )
              }
            >
              start slow request
            </button>
            <Link to={`/organization/${organizationName}/plans`}>
              go-to-plans
            </Link>
            <Link to="/organization/other-org/subscriptions">
              go-to-other-org
            </Link>
            <Link to={`/organization/${organizationName}/invoices`}>
              go-to-invoices
            </Link>
          </div>
        );
      },
    };
  },
);
// Plan information and similar pages render their own <Alerts />.
vi.mock(
  './OrganizationsList/Organization/Tabs/Settings/ChangePlan',
  async () => {
    const {default: Alerts} = await import('./Alerts');
    return {
      ChangePlan: ({organizationName}: {organizationName: string}) => (
        <div>
          <div>change-plan:{organizationName}</div>
          <Alerts />
        </div>
      ),
    };
  },
);

function renderAt(path: string) {
  return render(
    <MemoryRouter initialEntries={[path]}>
      <PluginMainRoot />
    </MemoryRouter>,
  );
}

describe('PluginMain billing routes', () => {
  it.each([
    ['/organization/my-org/invoices', 'invoice-list:my-org'],
    ['/organization/my-org/subscriptions', 'subscription-list:my-org'],
    ['/organization/my-org/plans', 'change-plan:my-org'],
  ])('renders %s instead of the not-found page', async (path, expected) => {
    renderAt(path);

    expect(await screen.findByText(expected)).toBeInTheDocument();
    expect(screen.queryByText('not-found-page')).not.toBeInTheDocument();
  });

  it('shows a subscription alert once on the console subscriptions page and drops it when leaving', async () => {
    // The console shell renders no global <Alerts />, so the subscriptions
    // route must render exactly one, and must not leave the alert behind for
    // pages that render their own.
    renderAt('/organization/my-org/subscriptions');
    await userEvent.click(await screen.findByRole('button', {name: 'attach'}));

    expect(
      await screen.findAllByText('Successfully attached subscription'),
    ).toHaveLength(1);

    await userEvent.click(screen.getByRole('link', {name: 'go-to-plans'}));
    expect(await screen.findByText('change-plan:my-org')).toBeInTheDocument();
    expect(
      screen.queryByText('Successfully attached subscription'),
    ).not.toBeInTheDocument();
  });

  it('does not show one organization’s subscription alert on another organization', async () => {
    // Moving between organizations keeps the same route mounted, so cleanup on
    // unmount alone would never run.
    renderAt('/organization/my-org/subscriptions');
    await userEvent.click(await screen.findByRole('button', {name: 'attach'}));
    expect(
      await screen.findAllByText('Successfully attached subscription'),
    ).toHaveLength(1);

    await userEvent.click(screen.getByRole('link', {name: 'go-to-other-org'}));
    expect(
      await screen.findByText('subscription-list:other-org'),
    ).toBeInTheDocument();
    expect(
      screen.queryByText('Successfully attached subscription'),
    ).not.toBeInTheDocument();
  });

  it('does not surface an alert that settles after leaving on a later page', async () => {
    // Hook-level mutation callbacks run after the component has unmounted. An
    // alert that lands while the user is on a page with no renderer must not
    // reappear on the next page that has one.
    renderAt('/organization/my-org/subscriptions');
    await userEvent.click(
      await screen.findByRole('button', {name: 'start slow request'}),
    );
    await userEvent.click(screen.getByRole('link', {name: 'go-to-invoices'}));
    expect(await screen.findByText('invoice-list:my-org')).toBeInTheDocument();

    await act(async () => pending.settle?.());

    await userEvent.click(
      screen.getByRole('link', {name: 'invoices-to-plans'}),
    );
    expect(await screen.findByText('change-plan:my-org')).toBeInTheDocument();
    expect(
      screen.queryByText('Late subscription failure'),
    ).not.toBeInTheDocument();
  });

  it('still serves the organization page and keeps the not-found fallback', async () => {
    const organization = renderAt('/organization/my-org');
    expect(await screen.findByText('organization-detail')).toBeInTheDocument();
    organization.unmount();

    renderAt('/organization/my-org/not-a-real-page');
    expect(await screen.findByText('not-found-page')).toBeInTheDocument();
  });
});
