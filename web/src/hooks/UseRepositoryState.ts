import {useMutation, useQueryClient} from '@tanstack/react-query';
import {AlertVariant, useUI} from 'src/contexts/UIContext';
import {
  RepositoryState,
  setRepositoryState,
} from 'src/resources/RepositoryResource';

export function useRepositoryState(
  org: string,
  repo: string,
  state: RepositoryState,
) {
  const queryClient = useQueryClient();
  const {addAlert} = useUI();
  const {
    mutate: setState,
    isLoading: loading,
    isError: error,
  } = useMutation(
    async (state: RepositoryState) => setRepositoryState(org, repo, state),
    {
      // Outcome alerts live here, not in per-call callbacks: those do not run
      // once the component unmounts (e.g. the user opens another settings tab
      // while the request is in flight), which would lose the toast.
      onSuccess: () => {
        queryClient.invalidateQueries(['repodetails', org, repo]);
        addAlert({
          variant: AlertVariant.Success,
          title: 'Repository state updated',
        });
      },
      onError: () => {
        addAlert({
          variant: AlertVariant.Failure,
          title: 'Failed to update repository state',
        });
      },
    },
  );

  return {
    state: state,
    setState: setState,
    loading: loading,
    error: error,
  };
}
