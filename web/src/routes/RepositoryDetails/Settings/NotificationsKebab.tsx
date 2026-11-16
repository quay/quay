import {useEffect, useState} from 'react';
import {
  Alert,
  AlertActionCloseButton,
  AlertGroup,
  Button,
  Dropdown,
  DropdownItem,
  DropdownList,
  MenuToggle,
  MenuToggleElement,
  Modal,
  ModalBody,
  ModalFooter,
  ModalHeader,
  ModalVariant,
} from '@patternfly/react-core';
import EllipsisVIcon from '@patternfly/react-icons/dist/esm/icons/ellipsis-v-icon';
import {useUpdateNotifications} from 'src/hooks/UseUpdateNotifications';
import Conditional from 'src/components/empty/Conditional';
import {AlertVariant, useUI} from 'src/contexts/UIContext';
import {
  isNotificationDisabled,
  RepoNotification,
} from 'src/resources/NotificationResource';

export default function NotificationsKebab({
  org,
  repo,
  notification,
}: NotificationsKebabProps) {
  const [isOpen, setIsOpen] = useState(false);
  const [isTestModalOpen, setIsTestModalOpen] = useState(false);
  const {addAlert} = useUI();
  const {
    deleteNotifications,
    errorDeletingNotification,
    resetDeletingNotification,
    successDeletingNotification,
    test,
    successTestingNotification,
    errorTestingNotification,
    resetTestingNotification,
    enableNotifications,
    errorEnablingNotification,
    resetEnablingNotification,
    successEnablingNotification,
  } = useUpdateNotifications(org, repo);

  useEffect(() => {
    if (successTestingNotification) {
      setIsTestModalOpen(true);
      resetTestingNotification();
    }
  }, [successTestingNotification]);

  useEffect(() => {
    if (successDeletingNotification) {
      addAlert({variant: AlertVariant.Success, title: 'Notification deleted'});
      resetDeletingNotification();
    }
  }, [successDeletingNotification]);

  useEffect(() => {
    if (errorDeletingNotification) {
      addAlert({
        variant: AlertVariant.Failure,
        title: 'Failed to delete notification',
      });
      resetDeletingNotification();
    }
  }, [errorDeletingNotification]);

  useEffect(() => {
    if (successEnablingNotification) {
      addAlert({variant: AlertVariant.Success, title: 'Notification enabled'});
      resetEnablingNotification();
    }
  }, [successEnablingNotification]);

  useEffect(() => {
    if (errorEnablingNotification) {
      addAlert({
        variant: AlertVariant.Failure,
        title: 'Failed to enable notification',
      });
      resetEnablingNotification();
    }
  }, [errorEnablingNotification]);

  return (
    <>
      <Conditional if={errorTestingNotification}>
        <AlertGroup isToast isLiveRegion>
          <Alert
            variant="danger"
            title={`Unable to test notification ${notification.title}`}
            actionClose={
              <AlertActionCloseButton onClose={resetTestingNotification} />
            }
          />
        </AlertGroup>
      </Conditional>
      <Modal
        variant={ModalVariant.small}
        isOpen={isTestModalOpen}
        onClose={() => setIsTestModalOpen(false)}
      >
        <ModalHeader title="Test Notification Queued" />
        <ModalBody>
          A test version of this notification has been queued and should appear
          shortly
        </ModalBody>
        <ModalFooter>
          <Button
            key="cancel"
            variant="primary"
            onClick={() => setIsTestModalOpen(false)}
          >
            Close
          </Button>
        </ModalFooter>
      </Modal>
      <Dropdown
        onSelect={() => setIsOpen(false)}
        toggle={(toggleRef: React.Ref<MenuToggleElement>) => (
          <MenuToggle
            ref={toggleRef}
            variant="plain"
            id={`${notification.uuid}-toggle-kebab`}
            data-testid={`${notification.uuid}-toggle-kebab`}
            onClick={() => setIsOpen(() => !isOpen)}
            isExpanded={isOpen}
          >
            <EllipsisVIcon />
          </MenuToggle>
        )}
        isOpen={isOpen}
        onOpenChange={(isOpen) => setIsOpen(isOpen)}
        shouldFocusToggleOnSelect
      >
        <DropdownList>
          <DropdownItem onClick={() => test(notification.uuid)}>
            Test Notification
          </DropdownItem>

          <DropdownItem onClick={() => deleteNotifications(notification.uuid)}>
            Delete Notification
          </DropdownItem>

          <Conditional if={isNotificationDisabled(notification)}>
            <DropdownItem
              onClick={() => enableNotifications(notification.uuid)}
            >
              Enable Notification
            </DropdownItem>
          </Conditional>
        </DropdownList>
      </Dropdown>
    </>
  );
}

interface NotificationsKebabProps {
  org: string;
  repo: string;
  notification: RepoNotification;
}
