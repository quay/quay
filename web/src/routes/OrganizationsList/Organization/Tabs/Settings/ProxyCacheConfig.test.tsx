import {render, screen, userEvent} from 'src/test-utils';
import {ProxyCacheConfig} from './ProxyCacheConfig';
import {useNamespaceReadOnly} from 'src/hooks/UseNamespaceReadOnly';
import {useFetchProxyCacheConfig} from 'src/hooks/UseProxyCache';

vi.mock('src/hooks/UseNamespaceReadOnly', () => ({
  useNamespaceReadOnly: vi.fn(),
}));
vi.mock('src/hooks/UseProxyCache', () => ({
  useFetchProxyCacheConfig: vi.fn(),
  useValidateProxyCacheConfig: () => ({proxyCacheConfigValidation: vi.fn()}),
  useCreateProxyCacheConfig: () => ({createProxyCacheConfigMutation: vi.fn()}),
  useDeleteProxyCacheConfig: () => ({deleteProxyCacheConfigMutation: vi.fn()}),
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
    nsPolicies: [],
    isLoading: false,
    isError: false,
  }),
}));
vi.mock('src/hooks/UseQuayConfig', () => ({
  useQuayConfigWithLoading: () => ({
    config: {features: {PROXY_CACHE: true}},
    isLoading: false,
  }),
}));

describe('ProxyCacheConfig', () => {
  it.each([true, false])(
    'checks write access to Save on an unconfigured cache (readonly=%s)',
    async (isReadOnly) => {
      vi.mocked(useNamespaceReadOnly).mockReturnValue(isReadOnly);
      vi.mocked(useFetchProxyCacheConfig).mockReturnValue({
        fetchedProxyCacheConfig: undefined,
        isLoadingProxyCacheConfig: false,
        errorLoadingProxyCacheConfig: null,
        isSuccessLoadingProxyCacheConfig: true,
        isErrorProxyCacheConfig: false,
        isProxyCacheConfigured: false,
      });
      render(<ProxyCacheConfig organizationName="myorg" isUser={false} />);
      await userEvent
        .setup()
        .type(screen.getByTestId('remote-registry-input'), 'docker.io');
      const save = screen.getByRole('button', {name: 'Save'});
      if (isReadOnly) expect(save).toBeDisabled();
      else expect(save).toBeEnabled();
    },
  );
  it.each([true, false])(
    'checks write access to Delete on a configured cache (readonly=%s)',
    (isReadOnly) => {
      vi.mocked(useNamespaceReadOnly).mockReturnValue(isReadOnly);
      vi.mocked(useFetchProxyCacheConfig).mockReturnValue({
        fetchedProxyCacheConfig: {
          upstream_registry: 'docker.io',
          expiration_s: 86400,
        },
        isLoadingProxyCacheConfig: false,
        errorLoadingProxyCacheConfig: null,
        isSuccessLoadingProxyCacheConfig: true,
        isErrorProxyCacheConfig: false,
        isProxyCacheConfigured: true,
      });
      render(<ProxyCacheConfig organizationName="myorg" isUser={false} />);
      expect(screen.getByRole('button', {name: 'Save'})).toBeDisabled();
      const remove = screen.getByRole('button', {name: 'Delete'});
      if (isReadOnly) expect(remove).toBeDisabled();
      else expect(remove).toBeEnabled();
    },
  );
});
