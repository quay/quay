import {act, render, screen} from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import {MemoryRouter} from 'react-router-dom';
import PluginMainRoot from './PluginMain';

// Lets a test settle an alert after the page that started it has unmounted,
// as a hook-level mutation callback does.
const pending = vi.hoisted(() => ({settle: null as null | (() => void)}));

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
vi.mock(
  './OrganizationsList/Organization/Tabs/TeamsAndMembership/TeamsView/ManageMembers/ManageMembersList',
  () => ({default: () => <div>manage-members</div>}),
);
vi.mock('./OverviewList/OverviewList', () => ({
  default: () => <div>overview-list</div>,
}));

// The repository list has no <Alerts /> of its own.
vi.mock('./RepositoriesList/RepositoriesList', async () => {
  const {Link} = await import('react-router-dom');
  return {
    default: () => (
      <div>
        <div>repositories-list</div>
        <Link to="/organization/myorg">list-to-organization</Link>
      </div>
    ),
  };
});

// Like the real repository pages, this stub renders no <Alerts /> of its own:
// it only adds alerts to the shared UI state, as the settings toasts do.
vi.mock('./RepositoryTagRouter', async () => {
  const {useUI, AlertVariant} = await import('src/contexts/UIContext');
  const {Link, useParams} = await import('react-router-dom');
  return {
    default: () => {
      const {addAlert} = useUI();
      // The route is /repository/:organizationName/*, so the repository is the splat.
      const repoName = useParams()['*'];
      return (
        <div>
          <div>repository-page:{repoName}</div>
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
          <button
            onClick={() =>
              new Promise<void>((resolve) => {
                pending.settle = resolve;
              }).then(() =>
                addAlert({
                  variant: AlertVariant.Failure,
                  title: 'Late repository failure',
                }),
              )
            }
          >
            start slow request
          </button>
          <Link to="/organization/myorg">go-to-organization</Link>
          <Link to="/repository/myorg/otherrepo">go-to-other-repo</Link>
          <Link to="/repository">go-to-repository-list</Link>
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

const click = async (name: string, role: 'button' | 'link' = 'button') =>
  userEvent.click(await screen.findByRole(role, {name}));

describe('PluginMain alerts', () => {
  beforeEach(() => {
    pending.settle = null;
  });

  it('shows a repository alert once in the console and drops it when leaving', async () => {
    // The console shell renders no global <Alerts />, so the repository route
    // must render exactly one, and must not leave the alert behind for pages
    // that render their own.
    renderAt('/repository/myorg/myrepo');
    await click('add repo alert');

    expect(await screen.findAllByText('Repository state updated')).toHaveLength(
      1,
    );

    await click('go-to-organization', 'link');
    expect(await screen.findByText('organization-page')).toBeInTheDocument();
    expect(
      screen.queryByText('Repository state updated'),
    ).not.toBeInTheDocument();
  });

  it('does not show one repository’s alert on another repository', async () => {
    // Moving between repositories keeps the same route mounted, so unmount
    // cleanup alone would never run.
    renderAt('/repository/myorg/myrepo');
    await click('add repo alert');
    expect(await screen.findAllByText('Repository state updated')).toHaveLength(
      1,
    );

    await click('go-to-other-repo', 'link');
    expect(
      await screen.findByText('repository-page:otherrepo'),
    ).toBeInTheDocument();
    expect(
      screen.queryByText('Repository state updated'),
    ).not.toBeInTheDocument();
  });

  it('does not surface an alert that settles after leaving on a later page', async () => {
    // Hook-level mutation callbacks run after the component has unmounted. An
    // alert that lands while the user is on a page with no renderer must not
    // reappear on the next page that has one.
    renderAt('/repository/myorg/myrepo');
    await click('start slow request');
    await click('go-to-repository-list', 'link');
    expect(await screen.findByText('repositories-list')).toBeInTheDocument();

    await act(async () => pending.settle?.());

    await click('list-to-organization', 'link');
    expect(await screen.findByText('organization-page')).toBeInTheDocument();
    expect(
      screen.queryByText('Late repository failure'),
    ).not.toBeInTheDocument();
  });

  it('does not double-render alerts on pages that render their own', async () => {
    renderAt('/organization/myorg');
    await click('add org alert');

    expect(
      await screen.findAllByText('Organization setting saved'),
    ).toHaveLength(1);
  });
});
