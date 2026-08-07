import {render, screen, waitFor} from 'src/test-utils';
import ImmutabilityPolicies from './ImmutabilityPolicies';
import {fetchProxyCacheConfig} from 'src/resources/ProxyCacheResource';

import type {ImmutabilityPolicy} from 'src/resources/ImmutabilityPolicyResource';

const mockPolicies = vi.hoisted(() => ({current: [] as ImmutabilityPolicy[]}));
const mockUseSuperuserPermissions = vi.hoisted(() =>
  vi.fn(() => ({isReadOnlySuperUser: false})),
);

vi.mock('src/hooks/UseSuperuserPermissions', () => ({
  useSuperuserPermissions: mockUseSuperuserPermissions,
}));

const mockUseQuayConfig = vi.hoisted(() => vi.fn());

vi.mock('src/hooks/UseQuayConfig', () => ({
  useQuayConfig: mockUseQuayConfig,
}));

vi.mock('src/resources/ProxyCacheResource', () => ({
  fetchProxyCacheConfig: vi.fn(),
  validateProxyCacheConfig: vi.fn(),
  createProxyCacheConfig: vi.fn(),
  deleteProxyCacheConfig: vi.fn(),
}));

vi.mock('src/hooks/UseOrgMirrorExists', () => ({
  useOrgMirrorExists: () => ({
    isOrgMirrored: false,
    isLoading: false,
    isError: false,
  }),
}));

vi.mock('src/hooks/UseNamespaceImmutabilityPolicies', () => ({
  useNamespaceImmutabilityPolicies: () => ({
    error: null,
    isSuccess: true,
    isLoading: false,
    nsPolicies: mockPolicies.current,
    dataUpdatedAt: 0,
  }),
  useCreateNamespaceImmutabilityPolicy: () => ({createPolicy: vi.fn()}),
  useUpdateNamespaceImmutabilityPolicy: () => ({updatePolicy: vi.fn()}),
  useDeleteNamespaceImmutabilityPolicy: () => ({deletePolicy: vi.fn()}),
}));

beforeEach(() => {
  mockPolicies.current = [];
  mockUseSuperuserPermissions.mockReturnValue({isReadOnlySuperUser: false});
});

function setProxyCacheFeature(enabled: boolean) {
  mockUseQuayConfig.mockReturnValue({features: {PROXY_CACHE: enabled}});
}

describe('ImmutabilityPolicies proxy cache guard', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('enables Add Policy without a lookup when PROXY_CACHE is disabled', () => {
    setProxyCacheFeature(false);
    render(<ImmutabilityPolicies org="myorg" />);

    expect(screen.getByTestId('add-immutability-policy-btn')).toBeEnabled();
    expect(
      screen.queryByTestId('proxy-cache-error-alert'),
    ).not.toBeInTheDocument();
    expect(
      screen.queryByTestId('proxy-cache-conflict-alert'),
    ).not.toBeInTheDocument();
    expect(fetchProxyCacheConfig).not.toHaveBeenCalled();
  });

  it('disables Add Policy when the proxy cache lookup fails', async () => {
    setProxyCacheFeature(true);
    vi.mocked(fetchProxyCacheConfig).mockRejectedValue(
      new Error('Request failed with status code 500'),
    );
    render(<ImmutabilityPolicies org="myorg" />);

    expect(
      await screen.findByTestId('proxy-cache-error-alert'),
    ).toBeInTheDocument();
    expect(screen.getByTestId('add-immutability-policy-btn')).toBeDisabled();
  });

  it('disables Add Policy when a proxy cache is configured', async () => {
    setProxyCacheFeature(true);
    vi.mocked(fetchProxyCacheConfig).mockResolvedValue({
      upstream_registry: 'docker.io',
      expiration_s: 86400,
    });
    render(<ImmutabilityPolicies org="myorg" />);

    expect(
      await screen.findByTestId('proxy-cache-conflict-alert'),
    ).toBeInTheDocument();
    await waitFor(() =>
      expect(screen.getByTestId('add-immutability-policy-btn')).toBeDisabled(),
    );
  });
});

describe('ImmutabilityPolicies readonly superuser guards', () => {
  beforeEach(() => {
    setProxyCacheFeature(false);
  });

  it('shows Add Policy to a writable user in the empty state', () => {
    render(<ImmutabilityPolicies organizationName="myorg" />);
    expect(screen.getByText('Add Policy')).toBeInTheDocument();
  });

  it('hides Add Policy from a readonly superuser in the empty state', () => {
    mockUseSuperuserPermissions.mockReturnValue({isReadOnlySuperUser: true});
    render(<ImmutabilityPolicies organizationName="myorg" />);
    expect(screen.queryByText('Add Policy')).not.toBeInTheDocument();
  });

  it.each([false, true])(
    'guards write actions with an existing policy when readonly is %s',
    async (isReadOnlySuperUser) => {
      mockUseSuperuserPermissions.mockReturnValue({isReadOnlySuperUser});
      mockPolicies.current = [
        {uuid: '1', tagPattern: 'latest', tagPatternMatches: true},
      ];
      render(<ImmutabilityPolicies organizationName="myorg" />);
      await screen.findByText('latest');
      for (const name of ['Add Policy', 'Edit policy', 'Delete policy']) {
        if (isReadOnlySuperUser) {
          expect(screen.queryByRole('button', {name})).not.toBeInTheDocument();
        } else {
          expect(screen.getByRole('button', {name})).toBeInTheDocument();
        }
      }
    },
  );
});
