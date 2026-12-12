import {useCurrentUser} from './UseCurrentUser';
import {useQuayConfig} from './UseQuayConfig';

// This restriction supplements the permission required by each action.
// Global read access does not revoke a user's own namespace or org-admin grant.
export function useNamespaceReadOnly(namespace: string) {
  const {user} = useCurrentUser();
  const config = useQuayConfig();

  if (
    !namespace ||
    !user ||
    user.anonymous ||
    !config ||
    config.registry_state === 'readonly'
  ) {
    return true;
  }
  if (!user.global_readonly_super_user || user.username === namespace) {
    return false;
  }
  return !user.organizations?.some(
    (org) => org.name === namespace && org.is_org_admin === true,
  );
}
