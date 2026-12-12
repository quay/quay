import {renderHook} from '@testing-library/react';
import {useNamespaceReadOnly} from './UseNamespaceReadOnly';
import {useCurrentUser} from './UseCurrentUser';
import {useQuayConfig} from './UseQuayConfig';

vi.mock('./UseCurrentUser');
vi.mock('./UseQuayConfig');

describe('useNamespaceReadOnly', () => {
  it.each([
    ['foreign', true, 'normal', true],
    ['member', true, 'normal', true],
    ['managed', true, 'normal', false],
    ['personal', true, 'normal', false],
    ['managed', true, 'readonly', true],
    ['managed', false, 'readonly', true],
    ['foreign', false, 'normal', false],
  ] as const)(
    'checks %s with readonly role %s in registry state %s',
    (namespace, readonlyRole, registryState, expected) => {
      vi.mocked(useCurrentUser).mockReturnValue({
        user: {
          username: 'personal',
          global_readonly_super_user: readonlyRole,
          organizations: [
            {name: 'managed', is_org_admin: true},
            {name: 'member', is_org_admin: false},
          ],
        },
      } as ReturnType<typeof useCurrentUser>);
      vi.mocked(useQuayConfig).mockReturnValue({
        registry_state: registryState,
      } as ReturnType<typeof useQuayConfig>);
      expect(
        renderHook(() => useNamespaceReadOnly(namespace)).result.current,
      ).toBe(expected);
    },
  );
});
