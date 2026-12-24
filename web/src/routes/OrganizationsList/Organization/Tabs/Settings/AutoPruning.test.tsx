import {render, screen} from 'src/test-utils';
import AutoPruning from './AutoPruning';

const mockUseNamespaceReadOnly = vi.hoisted(() => vi.fn(() => false));

const mockUseNamespaceAutoPrunePolicies = vi.hoisted(() =>
  vi.fn(() => ({
    error: null,
    isSuccess: true,
    isLoading: false,
    nsPolicies: [],
    dataUpdatedAt: 0,
  })),
);

vi.mock('src/hooks/UseNamespaceReadOnly', () => ({
  useNamespaceReadOnly: mockUseNamespaceReadOnly,
}));

vi.mock('src/hooks/UseNamespaceAutoPrunePolicies', () => ({
  useNamespaceAutoPrunePolicies: mockUseNamespaceAutoPrunePolicies,
  useCreateNamespaceAutoPrunePolicy: () => ({
    createPolicy: vi.fn(),
    successCreatePolicy: false,
    errorCreatePolicy: false,
    errorCreatePolicyDetails: null,
  }),
  useUpdateNamespaceAutoPrunePolicy: () => ({
    updatePolicy: vi.fn(),
    successUpdatePolicy: false,
    errorUpdatePolicy: false,
    errorUpdatePolicyDetails: null,
  }),
  useDeleteNamespaceAutoPrunePolicy: () => ({
    deletePolicy: vi.fn(),
    successDeletePolicy: false,
    errorDeletePolicy: false,
    errorDeletePolicyDetails: null,
  }),
}));

vi.mock('src/hooks/UseQuayConfig', () => ({
  useQuayConfig: () => ({config: {DEFAULT_NAMESPACE_AUTOPRUNE_POLICY: null}}),
}));

describe('AutoPruning', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    mockUseNamespaceReadOnly.mockReturnValue(false);
    mockUseNamespaceAutoPrunePolicies.mockReturnValue({
      error: null,
      isSuccess: true,
      isLoading: false,
      nsPolicies: [],
      dataUpdatedAt: 0,
    });
  });

  it('shows add policy button for non-readonly user', () => {
    mockUseNamespaceAutoPrunePolicies.mockReturnValue({
      error: null,
      isSuccess: true,
      isLoading: false,
      nsPolicies: [{method: 'number_of_tags', value: 10, uuid: '1'}],
      dataUpdatedAt: 1,
    });
    render(<AutoPruning org="myorg" isUser={false} />);
    expect(screen.getByText('Add Policy')).toBeInTheDocument();
  });

  it('hides add policy button for readonly superuser', () => {
    mockUseNamespaceReadOnly.mockReturnValue(true);
    mockUseNamespaceAutoPrunePolicies.mockReturnValue({
      error: null,
      isSuccess: true,
      isLoading: false,
      nsPolicies: [{method: 'number_of_tags', value: 10, uuid: '1'}],
      dataUpdatedAt: 1,
    });
    render(<AutoPruning org="myorg" isUser={false} />);
    expect(screen.queryByText('Add Policy')).not.toBeInTheDocument();
    expect(
      screen.getByTestId('namespace-autoprune-policy-value'),
    ).toHaveTextContent('10');
    expect(
      screen.queryByRole('button', {name: 'Save'}),
    ).not.toBeInTheDocument();
  });

  it('renders form for empty policies for non-readonly user', () => {
    render(<AutoPruning org="myorg" isUser={false} />);
    expect(screen.getByRole('button', {name: 'Save'})).toBeInTheDocument();
  });

  it('does not auto-open form for readonly superuser with empty policies', () => {
    mockUseNamespaceReadOnly.mockReturnValue(true);
    render(<AutoPruning org="myorg" isUser={false} />);
    expect(
      screen.queryByRole('button', {name: 'Save'}),
    ).not.toBeInTheDocument();
  });

  it('renders spinner while loading', () => {
    mockUseNamespaceAutoPrunePolicies.mockReturnValue({
      error: null,
      isSuccess: false,
      isLoading: true,
      nsPolicies: [],
      dataUpdatedAt: 0,
    });
    render(<AutoPruning org="myorg" isUser={false} />);
    expect(screen.getByRole('progressbar')).toBeInTheDocument();
  });
});
