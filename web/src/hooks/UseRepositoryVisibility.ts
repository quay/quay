import {useMutation, useQueryClient} from '@tanstack/react-query';
import {AlertVariant, useUI} from 'src/contexts/UIContext';
import {setRepositoryVisibility} from 'src/resources/RepositoryResource';

export function useRepositoryVisibility(org: string, repo: string) {
  const queryClient = useQueryClient();
  const {addAlert} = useUI();

  const {
    mutate: setVisibility,
    isLoading: loading,
    isError: error,
  } = useMutation(
    async (visibility: string) =>
      setRepositoryVisibility(org, repo, visibility),
    {
      // Outcome alerts live here, not in per-call callbacks: those do not run
      // once the component unmounts (e.g. the user opens another settings tab
      // while the request is in flight), which would lose the toast.
      onSuccess: (_, visibility) => {
        queryClient.invalidateQueries(['repodetails', org, repo]);
        addAlert({
          variant: AlertVariant.Success,
          title: `Repository visibility changed to ${visibility}`,
        });
      },
      onError: () => {
        addAlert({
          variant: AlertVariant.Failure,
          title: 'Failed to change repository visibility',
        });
      },
    },
  );

  return {
    setVisibility: setVisibility,
    loading: loading,
    error: error,
  };
}
