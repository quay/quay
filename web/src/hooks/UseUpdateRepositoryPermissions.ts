import {useMutation, useQueryClient} from '@tanstack/react-query';
import {AlertVariant, useUI} from 'src/contexts/UIContext';
import {
  bulkDeleteRepoPermissions,
  bulkSetRepoPermissions,
  RepoMember,
  RepoRole,
} from 'src/resources/RepositoryResource';

interface UpdateRepositoryPermissionsOptions {
  /**
   * Raise an alert when permissions are added. Done in the mutation's own
   * callback (not in the component) because the add form closes its drawer on
   * success, so a component-level alert would be lost. Off by default: this
   * hook also changes roles and deletes permissions, which are not announced.
   * A failure is not announced here: the add form shows it inline.
   */
  reportOutcomes?: boolean;
}

export function useUpdateRepositoryPermissions(
  org: string,
  repo: string,
  {reportOutcomes = false}: UpdateRepositoryPermissionsOptions = {},
) {
  const queryClient = useQueryClient();
  const {addAlert} = useUI();
  const {
    mutate: setPermissions,
    isError: errorSetPermissions,
    isSuccess: successSetPermissions,
    reset: resetSetRepoPermissions,
  } = useMutation(
    async ({
      members,
      newRole,
    }: {
      members: RepoMember[] | RepoMember;
      newRole: RepoRole;
    }) => {
      members = Array.isArray(members) ? members : [members];
      return bulkSetRepoPermissions(members, newRole);
    },
    {
      onSuccess: (_, variables) => {
        queryClient.invalidateQueries(['teamrepopermissions']);
        queryClient.invalidateQueries(['userrepopermissions']);
        if (reportOutcomes) {
          const added = Array.isArray(variables.members)
            ? variables.members
            : [variables.members];
          addAlert({
            variant: AlertVariant.Success,
            title:
              added.length === 1
                ? `Permission added for ${added[0].name}`
                : `Permissions added for ${added.length} members`,
          });
        }
      },
    },
  );

  const {
    mutate: deletePermissions,
    isError: errorDeletePermissions,
    isSuccess: successDeletePermissions,
    reset: resetDeleteRepoPermissions,
  } = useMutation(
    async (members: RepoMember[] | RepoMember) => {
      members = Array.isArray(members) ? members : [members];
      return bulkDeleteRepoPermissions(members);
    },
    {
      onSuccess: (_, variables) => {
        queryClient.invalidateQueries(['teamrepopermissions']);
        queryClient.invalidateQueries(['userrepopermissions']);
      },
    },
  );

  return {
    setPermissions: setPermissions,
    errorSetPermissions: errorSetPermissions,
    successSetPermissions: successSetPermissions,
    resetSetRepoPermissions: resetSetRepoPermissions,

    deletePermissions: deletePermissions,
    errorDeletePermissions: errorDeletePermissions,
    successDeletePermissions: successDeletePermissions,
    resetDeleteRepoPermissions: resetDeleteRepoPermissions,
  };
}
