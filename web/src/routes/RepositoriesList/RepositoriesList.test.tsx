import {render, screen} from 'src/test-utils';
import RepositoriesList from './RepositoriesList';

const mockUseQuayConfig = vi.hoisted(() =>
  vi.fn(() => ({
    features: {QUOTA_MANAGEMENT: false, EDIT_QUOTA: false},
  })),
);
const mockUseFetchOrganizationQuota = vi.hoisted(() =>
  vi.fn(() => ({organizationQuota: null})),
);
// Navigation state, as passed by `navigate('/repository', {state})`.
const mockLocation = vi.hoisted(() => ({
  state: null as null | {deletedRepository?: string},
}));

// Minimal stubs for hooks unrelated to the spinner logic
// Breaks: RepositoriesList → Breadcrumb → NavigationPath → OrganizationsList → Organizations.scss (Sass compat issue in test env)
vi.mock('src/components/breadcrumb/Breadcrumb', () => ({
  QuayBreadcrumb: () => null,
}));

vi.mock('react-router-dom', async () => {
  const actual = await vi.importActual('react-router-dom');
  return {
    ...actual,
    useLocation: () => ({
      pathname: '/repository',
      search: '',
      hash: '',
      state: mockLocation.state,
    }),
    Link: ({children, to}: {children: React.ReactNode; to: string}) => (
      <a href={to}>{children}</a>
    ),
  };
});

vi.mock('src/hooks/UseQuayConfig', () => ({
  useQuayConfig: mockUseQuayConfig,
}));

const mockUseCurrentUser = vi.hoisted(() => vi.fn());
vi.mock('src/hooks/UseCurrentUser', () => ({
  useCurrentUser: mockUseCurrentUser,
}));

const mockUseSuperuserPermissions = vi.hoisted(() => vi.fn());
vi.mock('src/hooks/UseSuperuserPermissions', () => ({
  useSuperuserPermissions: mockUseSuperuserPermissions,
}));

vi.mock('src/hooks/UseQuotaManagement', () => ({
  useFetchOrganizationQuota: mockUseFetchOrganizationQuota,
}));

vi.mock('src/hooks/UseDeleteRepositories', () => ({
  useDeleteRepositories: () => ({
    deleteRepositories: vi.fn(),
    errorDeleteRepositories: null,
    successDeleteRepositories: false,
  }),
}));

const mockSetSearch = vi.fn();
const baseReposHook = {
  repos: [
    {namespace: 'testorg', name: 'my-repo', is_public: true, last_modified: 0},
  ],
  loading: false,
  error: null,
  search: {query: '', field: 'name', isRegEx: false},
  setSearch: mockSetSearch,
  searchFilter: null,
  truncated: false,
};

const mockUseRepositories = vi.fn(() => baseReposHook);
vi.mock('src/hooks/UseRepositories', () => ({
  useRepositories: (...args: unknown[]) => mockUseRepositories(...args),
}));

// usePaginatedSortableTable controls filteredData (what the table renders)
const mockPaginatedTable = vi.fn();
vi.mock('../../hooks/usePaginatedSortableTable', () => ({
  usePaginatedSortableTable: (...args: unknown[]) =>
    mockPaginatedTable(...args),
}));

const basePaginatedReturn = {
  filteredData: [],
  paginatedData: [],
  getSortableSort: () => undefined,
  paginationProps: {
    total: 0,
    perPage: 25,
    page: 1,
    setPage: vi.fn(),
    setPerPage: vi.fn(),
  },
};

const oneRepo = {
  namespace: 'testorg',
  name: 'my-repo',
  is_public: true,
  size: 0,
  last_modified: 0,
};

describe('RepositoriesList — deleted repository confirmation (PROJQUAY-8935)', () => {
  beforeEach(() => {
    mockUseCurrentUser.mockReturnValue({
      user: {username: 'testuser', can_create_repo: true, organizations: []},
    });
    mockUseSuperuserPermissions.mockReturnValue({isReadOnlySuperUser: false});
    mockUseQuayConfig.mockReturnValue({
      features: {QUOTA_MANAGEMENT: false, EDIT_QUOTA: false},
    });
    mockUseFetchOrganizationQuota.mockReturnValue({organizationQuota: null});
    mockUseRepositories.mockReturnValue(baseReposHook);
    mockPaginatedTable.mockReturnValue(basePaginatedReturn);
  });

  afterEach(() => {
    mockLocation.state = null;
  });

  it('confirms a repository that was just deleted from its settings page', () => {
    // The standalone shell clears alerts on every route change, so this page
    // renders the confirmation itself from the navigation state.
    mockLocation.state = {deletedRepository: 'myorg/myrepo'};

    render(<RepositoriesList organizationName={null} />);

    expect(
      screen.getByText('Successfully deleted repository myorg/myrepo'),
    ).toBeVisible();
  });

  it('shows no confirmation on a normal visit', () => {
    render(<RepositoriesList organizationName={null} />);

    expect(screen.queryByText(/Successfully deleted repository/)).toBeNull();
  });
});

describe('RepositoriesList — search empty state (PROJQUAY-11217)', () => {
  beforeEach(() => {
    mockUseCurrentUser.mockReturnValue({
      user: {
        username: 'testuser',
        can_create_repo: true,
        organizations: [],
      },
    });
    mockUseSuperuserPermissions.mockReturnValue({isReadOnlySuperUser: false});
    mockUseQuayConfig.mockReturnValue({
      features: {QUOTA_MANAGEMENT: false, EDIT_QUOTA: false},
    });
    mockUseFetchOrganizationQuota.mockReturnValue({organizationQuota: null});
    mockUseRepositories.mockReturnValue(baseReposHook);
    mockPaginatedTable.mockReturnValue(basePaginatedReturn);
  });

  it('shows a spinner while data is loading', () => {
    mockUseRepositories.mockReturnValue({
      ...baseReposHook,
      loading: true,
      repos: [],
    });
    mockPaginatedTable.mockReturnValue({
      ...basePaginatedReturn,
      filteredData: [],
    });

    render(<RepositoriesList organizationName="testorg" />);

    expect(screen.queryByRole('progressbar')).toBeInTheDocument();
    expect(screen.queryByText('No repositories found')).not.toBeInTheDocument();
  });

  it('shows "No repositories found" when search returns no results (regression: PROJQUAY-11217)', () => {
    // loading=false, repos has items, but the filter matched nothing → filteredData=[]
    mockUseRepositories.mockReturnValue({
      ...baseReposHook,
      loading: false,
      repos: [
        {
          namespace: 'testorg',
          name: 'my-repo',
          is_public: true,
          last_modified: 0,
        },
      ],
    });
    mockPaginatedTable.mockReturnValue({
      ...basePaginatedReturn,
      filteredData: [],
    });

    render(<RepositoriesList organizationName="testorg" />);

    expect(screen.getByText('No repositories found')).toBeInTheDocument();
    expect(screen.queryByRole('progressbar')).not.toBeInTheDocument();
  });

  it('renders repository rows when results are present', () => {
    mockUseRepositories.mockReturnValue({...baseReposHook, loading: false});
    mockPaginatedTable.mockReturnValue({
      ...basePaginatedReturn,
      filteredData: [oneRepo],
      paginatedData: [oneRepo],
    });

    render(<RepositoriesList organizationName="testorg" />);

    expect(screen.getByText('my-repo')).toBeInTheDocument();
    expect(screen.queryByRole('progressbar')).not.toBeInTheDocument();
    expect(screen.queryByText('No repositories found')).not.toBeInTheDocument();
  });

  it('disables quota fetching when quota features are disabled for user namespaces', () => {
    mockUseRepositories.mockReturnValue({...baseReposHook, loading: false});
    mockPaginatedTable.mockReturnValue({
      ...basePaginatedReturn,
      filteredData: [oneRepo],
      paginatedData: [oneRepo],
    });

    render(
      <RepositoriesList
        organizationName="testuser"
        isUserOrganization={true}
      />,
    );

    expect(mockUseFetchOrganizationQuota).toHaveBeenCalledWith(
      'testuser',
      'self',
      false,
    );
  });

  it('enables quota fetching when both quota features are enabled', () => {
    mockUseQuayConfig.mockReturnValue({
      features: {QUOTA_MANAGEMENT: true, EDIT_QUOTA: true},
    });
    mockUseRepositories.mockReturnValue({...baseReposHook, loading: false});
    mockPaginatedTable.mockReturnValue({
      ...basePaginatedReturn,
      filteredData: [oneRepo],
      paginatedData: [oneRepo],
    });

    render(
      <RepositoriesList
        organizationName="testuser"
        isUserOrganization={true}
      />,
    );

    expect(mockUseFetchOrganizationQuota).toHaveBeenCalledWith(
      'testuser',
      'self',
      true,
    );
  });

  it('shows create repository for a global readonly superuser with scoped create permission', () => {
    mockUseCurrentUser.mockReturnValue({
      user: {
        username: 'readonly',
        can_create_repo: true,
        organizations: [
          {name: 'managedorg', can_create_repo: true, is_org_admin: true},
        ],
      },
    });
    mockUseSuperuserPermissions.mockReturnValue({isReadOnlySuperUser: true});
    mockUseRepositories.mockReturnValue({...baseReposHook, loading: false});
    mockPaginatedTable.mockReturnValue({
      ...basePaginatedReturn,
      filteredData: [oneRepo],
      paginatedData: [oneRepo],
    });

    render(<RepositoriesList organizationName="managedorg" />);

    expect(
      screen.getByRole('button', {name: 'Create Repository'}),
    ).toBeVisible();
    expect(screen.queryByRole('checkbox', {name: 'Select row 0'})).toBeNull();
  });

  it('hides the create repository toolbar action in registry readonly mode despite scoped create permission', () => {
    mockUseCurrentUser.mockReturnValue({
      user: {
        username: 'readonly',
        can_create_repo: true,
        organizations: [
          {name: 'managedorg', can_create_repo: true, is_org_admin: true},
        ],
      },
    });
    mockUseSuperuserPermissions.mockReturnValue({isReadOnlySuperUser: true});
    mockUseQuayConfig.mockReturnValue({
      features: {QUOTA_MANAGEMENT: false, EDIT_QUOTA: false},
      registry_state: 'readonly',
    });
    mockUseRepositories.mockReturnValue({...baseReposHook, loading: false});
    mockPaginatedTable.mockReturnValue({
      ...basePaginatedReturn,
      filteredData: [oneRepo],
      paginatedData: [oneRepo],
    });

    render(<RepositoriesList organizationName="managedorg" />);

    expect(
      screen.queryByRole('button', {name: 'Create Repository'}),
    ).not.toBeInTheDocument();
  });

  it('hides the create repository empty-state action in registry readonly mode despite scoped create permission', () => {
    mockUseCurrentUser.mockReturnValue({
      user: {
        username: 'readonly',
        can_create_repo: true,
        organizations: [
          {name: 'managedorg', can_create_repo: true, is_org_admin: true},
        ],
      },
    });
    mockUseSuperuserPermissions.mockReturnValue({isReadOnlySuperUser: true});
    mockUseQuayConfig.mockReturnValue({
      features: {QUOTA_MANAGEMENT: false, EDIT_QUOTA: false},
      registry_state: 'readonly',
    });
    mockUseRepositories.mockReturnValue({
      ...baseReposHook,
      loading: false,
      repos: [],
    });
    mockPaginatedTable.mockReturnValue(basePaginatedReturn);

    render(<RepositoriesList organizationName="managedorg" />);

    expect(
      screen.queryByRole('button', {name: 'Create Repository'}),
    ).not.toBeInTheDocument();
  });

  it('shows create repository for a global readonly superuser in their own namespace', () => {
    mockUseCurrentUser.mockReturnValue({
      user: {
        username: 'readonly',
        can_create_repo: true,
        organizations: [],
      },
    });
    mockUseSuperuserPermissions.mockReturnValue({isReadOnlySuperUser: true});
    mockUseRepositories.mockReturnValue({...baseReposHook, loading: false});
    mockPaginatedTable.mockReturnValue({
      ...basePaginatedReturn,
      filteredData: [oneRepo],
      paginatedData: [oneRepo],
    });

    render(<RepositoriesList organizationName="readonly" isUserOrganization />);

    expect(
      screen.getByRole('button', {name: 'Create Repository'}),
    ).toBeVisible();
  });

  it('preserves create repository for a full superuser without scoped membership', () => {
    mockUseCurrentUser.mockReturnValue({
      user: {
        username: 'fullsuperuser',
        super_user: true,
        can_create_repo: false,
        organizations: [],
      },
    });
    mockUseSuperuserPermissions.mockReturnValue({isReadOnlySuperUser: false});
    mockUseRepositories.mockReturnValue({...baseReposHook, loading: false});
    mockPaginatedTable.mockReturnValue({
      ...basePaginatedReturn,
      filteredData: [oneRepo],
      paginatedData: [oneRepo],
    });

    render(<RepositoriesList organizationName="unmanagedorg" />);

    expect(
      screen.getByRole('button', {name: 'Create Repository'}),
    ).toBeVisible();
  });

  it('hides create repository for a global readonly superuser without scoped create permission', () => {
    mockUseCurrentUser.mockReturnValue({
      user: {
        username: 'readonly',
        can_create_repo: true,
        organizations: [
          {name: 'managedorg', can_create_repo: true, is_org_admin: true},
        ],
      },
    });
    mockUseSuperuserPermissions.mockReturnValue({isReadOnlySuperUser: true});
    mockUseRepositories.mockReturnValue({...baseReposHook, loading: false});
    mockPaginatedTable.mockReturnValue({
      ...basePaginatedReturn,
      filteredData: [oneRepo],
      paginatedData: [oneRepo],
    });

    render(<RepositoriesList organizationName="unmanagedorg" />);

    expect(
      screen.queryByRole('button', {name: 'Create Repository'}),
    ).not.toBeInTheDocument();
  });
});
