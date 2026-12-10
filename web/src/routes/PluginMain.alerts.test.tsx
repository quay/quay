import {render, screen} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import {MemoryRouter} from 'react-router-dom';
import PluginMainRoot from './PluginMain';

vi.mock('@redhat-cloud-services/frontend-components/useChrome', () => ({
  default: () => ({
    isProd: () => true,
    auth: {getToken: () => Promise.resolve('token')},
  }),
}));

vi.mock('src/hooks/UseQuayConfig', () => ({
  useQuayConfig: () => ({config: {}, features: {}}),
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

// Route components are lazy-loaded; replace them with stubs.
vi.mock('./OrganizationsList/OrganizationsList', () => ({
  default: () => <div>organizations-list</div>,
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

// Like the real repository pages, this stub renders no <Alerts /> of its own:
// it only adds an alert to the shared UI state, as the settings toasts do.
vi.mock('./RepositoryTagRouter', async () => {
  const {useUI, AlertVariant} = await import('src/contexts/UIContext');
  const {Link} = await import('react-router-dom');
  return {
    default: () => {
      const {addAlert} = useUI();
      return (
        <div>
          <div>repository-page</div>
          <button
            onClick={() =>
              addAlert({
                variant: AlertVariant.Success,
                title: 'Repository state updated',
              })
            }
          >
            add repo alert
          </button>
          <Link to="/organization/myorg">go-to-organization</Link>
        </div>
      );
    },
  };
});

// Like GeneralSettings, QuotaManagement and ProxyCacheConfig, the organization
// page renders its own <Alerts />.
vi.mock('./OrganizationsList/Organization/Organization', async () => {
  const {useUI, AlertVariant} = await import('src/contexts/UIContext');
  const {default: Alerts} = await import('./Alerts');
  return {
    default: () => {
      const {addAlert} = useUI();
      return (
        <div>
          <div>organization-page</div>
          <button
            onClick={() =>
              addAlert({
                variant: AlertVariant.Success,
                title: 'Organization setting saved',
              })
            }
          >
            add org alert
          </button>
          <Alerts />
        </div>
      );
    },
  };
});

function renderAt(path: string) {
  return render(
    <MemoryRouter initialEntries={[path]}>
      <PluginMainRoot />
    </MemoryRouter>,
  );
}

describe('PluginMain alerts', () => {
  it('shows a repository alert once in the console and drops it when leaving', async () => {
    // The console shell renders no global <Alerts />, so the repository route
    // must render exactly one, and must not leave the alert behind for pages
    // that render their own.
    renderAt('/repository/myorg/myrepo');
    await userEvent.click(
      await screen.findByRole('button', {name: 'add repo alert'}),
    );

    expect(await screen.findAllByText('Repository state updated')).toHaveLength(
      1,
    );

    await userEvent.click(
      screen.getByRole('link', {name: 'go-to-organization'}),
    );
    expect(await screen.findByText('organization-page')).toBeInTheDocument();
    expect(
      screen.queryByText('Repository state updated'),
    ).not.toBeInTheDocument();
  });

  it('does not double-render alerts on pages that render their own', async () => {
    renderAt('/organization/myorg');
    await userEvent.click(
      await screen.findByRole('button', {name: 'add org alert'}),
    );

    expect(
      await screen.findAllByText('Organization setting saved'),
    ).toHaveLength(1);
  });
});
