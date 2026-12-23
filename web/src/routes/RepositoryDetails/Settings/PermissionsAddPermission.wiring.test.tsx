import {render} from 'src/test-utils';
import AddPermissions from './PermissionsAddPermission';

// The form closes its drawer as soon as the permission is added, so the
// confirmation has to come from the hook, which outlives the form. That only
// happens if the form opts in, and role changes (same hook) must not.
const useUpdateRepositoryPermissionsSpy = vi.hoisted(() => vi.fn());

vi.mock('src/hooks/UseUpdateRepositoryPermissions', () => ({
  useUpdateRepositoryPermissions: (...args: unknown[]) => {
    useUpdateRepositoryPermissionsSpy(...args);
    return {
      setPermissions: vi.fn(),
      errorSetPermissions: false,
      successSetPermissions: false,
      resetSetRepoPermissions: vi.fn(),
    };
  },
}));
vi.mock('src/hooks/useRobotAccounts', () => ({
  useFetchRobotAccounts: () => ({robots: []}),
}));
vi.mock('src/hooks/UseQuayConfig', () => ({
  useQuayConfig: () => ({config: {}}),
}));
vi.mock('src/hooks/UseOrganizations', () => ({
  useOrganizations: () => ({usernames: []}),
}));
vi.mock('src/components/EntitySearch', () => ({default: () => null}));

describe('AddPermissions reports its outcome through the hook', () => {
  it('opts in to reportOutcomes', () => {
    render(
      <AddPermissions
        org="myorg"
        repo="myrepo"
        teams={[]}
        closeDrawer={vi.fn()}
        isCreateRobotModalOpen={false}
        setIsCreateRobotModalOpen={vi.fn()}
        isTeamModalOpen={false}
        setIsTeamModalOpen={vi.fn()}
        selectedEntity={null}
        setSelectedEntity={vi.fn()}
      />,
    );

    expect(useUpdateRepositoryPermissionsSpy).toHaveBeenCalledWith(
      'myorg',
      'myrepo',
      {reportOutcomes: true},
    );
  });
});
