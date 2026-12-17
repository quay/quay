import {useMutation, useQueryClient} from '@tanstack/react-query';
import {
  bulkDeleteNotifications,
  bulkEnableNotifications,
  createNotification,
  testNotification,
} from 'src/resources/NotificationResource';
import {RepoNotification} from 'src/resources/NotificationResource';
import {AlertVariant, useUI} from 'src/contexts/UIContext';

interface UpdateNotificationsOptions {
  /**
   * Raise a toast for each delete and enable outcome, and for a created
   * notification. Done in the mutation's own callbacks (not in the component)
   * so the toast still appears if the component unmounts, e.g. the user
   * changes page while the request is in flight, or the create form closes its
   * drawer on success. Off by default: bulk actions report their own outcomes.
   * A failed create is not announced here: the create form shows it inline.
   */
  reportOutcomes?: boolean;
}

export function useUpdateNotifications(
  org: string,
  repo: string,
  {reportOutcomes = false}: UpdateNotificationsOptions = {},
) {
  const queryClient = useQueryClient();
  const {addAlert} = useUI();
  const report = (variant: AlertVariant, title: string) => {
    if (reportOutcomes) addAlert({variant, title});
  };
  const {
    mutate: create,
    error: errorCreatingNotification,
    isSuccess: successCreatingNotification,
    reset: resetCreatingNotification,
  } = useMutation(
    async (notification: RepoNotification) =>
      createNotification(org, repo, notification),
    {
      onSuccess: (_, variables) => {
        queryClient.invalidateQueries(['reponotifications']);
        report(AlertVariant.Success, 'Notification created');
      },
    },
  );

  const {
    mutate: removeNotification,
    isError: errorDeletingNotification,
    isSuccess: successDeletingNotification,
    reset: resetDeletingNotification,
  } = useMutation(
    async (uuids: string | string[]) => {
      uuids = Array.isArray(uuids) ? uuids : [uuids];
      return bulkDeleteNotifications(org, repo, uuids);
    },
    {
      onSuccess: (_, variables) => {
        queryClient.invalidateQueries(['reponotifications']);
        report(AlertVariant.Success, 'Notification deleted');
      },
      onError: () => {
        report(AlertVariant.Failure, 'Failed to delete notification');
      },
    },
  );

  const {
    mutate: test,
    isError: errorTestingNotification,
    isSuccess: successTestingNotification,
    reset: resetTestingNotification,
  } = useMutation(async (uuid: string) => testNotification(org, repo, uuid), {
    onSuccess: () => {
      // Test notifications are queued asynchronously on the backend
      // Delay the refetch to give the backend time to create the notification
      setTimeout(() => {
        queryClient.invalidateQueries({queryKey: ['notifications']});
      }, 2000);
    },
  });

  const {
    mutate: enable,
    isError: errorEnablingNotification,
    isSuccess: successEnablingNotification,
    reset: resetEnablingNotification,
  } = useMutation(
    async (uuids: string | string[]) => {
      uuids = Array.isArray(uuids) ? uuids : [uuids];
      return bulkEnableNotifications(org, repo, uuids);
    },
    {
      onSuccess: (_, variables) => {
        queryClient.invalidateQueries(['reponotifications']);
        report(AlertVariant.Success, 'Notification enabled');
      },
      onError: () => {
        report(AlertVariant.Failure, 'Failed to enable notification');
      },
    },
  );
  let errorCreationMessage = null;
  if (errorCreatingNotification != null) {
    errorCreationMessage = (errorCreatingNotification as any)?.response?.data
      ?.detail
      ? (errorCreatingNotification as any)?.response?.data?.detail
      : 'Unable to create notification';
  }

  return {
    create: create,
    successCreatingNotification: successCreatingNotification,
    errorCreatingNotification: errorCreationMessage,
    resetCreatingNotification: resetCreatingNotification,

    deleteNotifications: removeNotification,
    errorDeletingNotification: errorDeletingNotification,
    successDeletingNotification: successDeletingNotification,
    resetDeletingNotification: resetDeletingNotification,

    test: test,
    errorTestingNotification: errorTestingNotification,
    successTestingNotification: successTestingNotification,
    resetTestingNotification: resetTestingNotification,

    enableNotifications: enable,
    errorEnablingNotification: errorEnablingNotification,
    successEnablingNotification: successEnablingNotification,
    resetEnablingNotification: resetEnablingNotification,
  };
}
