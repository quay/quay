import {Table, Tbody, Td, Th, Thead, Tr} from '@patternfly/react-table';
import {
  Button,
  Spinner,
  Modal,
  ModalVariant,
  ModalHeader,
  ModalBody,
  ModalFooter,
} from '@patternfly/react-core';
import {useEffect, useState} from 'react';
import Empty from 'src/components/empty/Empty';
import {CubesIcon} from '@patternfly/react-icons';
import {AlertVariant, useUI} from 'src/contexts/UIContext';
import SetRepoPermissionsToolbar from './SetRepoPermissionsForTeamToolbar';
import {
  ITeamRepoPerms,
  useFetchRepoPermForTeam,
  useUpdateTeamRepoPerm,
} from 'src/hooks/UseTeams';
import {SetRepoPermForTeamRoleDropDown} from './SetRepoPermForTeamRoleDropDown';
import {getErrorMessageFromUnknown} from 'src/resources/ErrorHandling';
import {formatDate} from 'src/libs/utils';

export const setRepoPermForTeamColumnNames = {
  repoName: 'Repository',
  permissions: 'Permissions',
  lastUpdate: 'Last Updated',
};

export default function SetRepoPermissionForTeamModal(
  props: SetRepoPermissionForTeamModalProps,
) {
  const {
    teamRepoPerms,
    paginatedTeamRepoPerms,
    filteredTeamRepoPerms,
    loading,
    page,
    setPage,
    perPage,
    setPerPage,
    search,
    setSearch,
  } = useFetchRepoPermForTeam(props.organizationName, props.teamName);

  const {
    updateRepoPerm,
    errorUpdateRepoPerm,
    detailedErrorUpdateRepoPerm,
    successUpdateRepoPerm,
  } = useUpdateTeamRepoPerm(props.organizationName, props.teamName);

  const [selectedRepoPerms, setSelectedRepoPerms] = useState<ITeamRepoPerms[]>(
    [],
  );
  const [modifiedRepoPerms, setModifiedRepoPerms] = useState<ITeamRepoPerms[]>(
    [],
  );
  const [isKebabOpen, setKebabOpen] = useState(false);
  const {addAlert} = useUI();

  useEffect(() => {
    if (successUpdateRepoPerm) {
      addAlert({
        variant: AlertVariant.Success,
        title: `Updated repo perm for team: ${props.teamName} successfully`,
      });
      props.handleModalToggle();
    }
    if (errorUpdateRepoPerm) {
      const errorUpdatingRepoPermMessage = (
        <>
          {Array.from(detailedErrorUpdateRepoPerm.getErrors()).map(
            ([repoPerm, error]) => (
              <p key={repoPerm}>
                Could not update repo permission for {repoPerm}:{' '}
                {getErrorMessageFromUnknown(error.error)}
              </p>
            ),
          )}
        </>
      );
      addAlert({
        variant: AlertVariant.Failure,
        title: `Could not update repo permissions`,
        message: errorUpdatingRepoPermMessage,
      });
    }
  }, [successUpdateRepoPerm, errorUpdateRepoPerm]);

  const onSelectRepoPerm = (
    repoPerm: ITeamRepoPerms,
    rowIndex: number,
    isSelecting: boolean,
  ) => {
    setSelectedRepoPerms((prevSelected) => {
      const otherSelectedRepoPerms = prevSelected.filter(
        (t) => t.repoName !== repoPerm.repoName,
      );
      return isSelecting
        ? [...otherSelectedRepoPerms, repoPerm]
        : otherSelectedRepoPerms;
    });
  };

  const setRepoPermForTeamHandler = () => {
    // Filter to only update records which have modified role
    const updatedRepoPerms = modifiedRepoPerms.filter((modifiedPerm) =>
      teamRepoPerms.find(
        (teamPerm) =>
          teamPerm.repoName === modifiedPerm.repoName &&
          teamPerm.role !== modifiedPerm.role,
      ),
    );
    setModifiedRepoPerms(updatedRepoPerms);

    if (updatedRepoPerms?.length > 0) {
      updateRepoPerm({teamRepoPerms: updatedRepoPerms});
    } else {
      props.handleModalToggle();
    }
  };

  if (loading) {
    return <Spinner />;
  }

  const isItemSelected = (repoPerm) =>
    selectedRepoPerms.some((t) => t.repoName === repoPerm.repoName);

  const fetchRepoPermission = (repoPerm) => {
    for (const item of modifiedRepoPerms) {
      if (repoPerm.repoName == item.repoName) {
        return item.role;
      }
    }
    return 'None';
  };

  const updateModifiedRepoPerms = (
    roleName: string,
    repoPerm: ITeamRepoPerms,
  ) => {
    // Remove item if already present
    setModifiedRepoPerms((prev) => [
      ...prev.filter((item) => item.repoName !== repoPerm.repoName),
      {
        repoName: repoPerm.repoName,
        role: roleName,
        lastModified: repoPerm.lastModified,
      },
    ]);
  };

  const emptyPermComponent = (
    <Empty
      title="No matching repositories found"
      icon={CubesIcon}
      body="Either no repositories exist yet or you may not have permission to view any."
    />
  );

  return (
    <Modal
      variant={ModalVariant.large}
      isOpen={props.isModalOpen}
      onClose={props.handleModalToggle}
    >
      <ModalHeader
        title={
          props.isReadOnly
            ? `Repository permissions for ${props.teamName}`
            : `Set repository permissions for ${props.teamName}`
        }
      />
      <ModalBody>
        {!teamRepoPerms?.length ? (
          emptyPermComponent
        ) : (
          <SetRepoPermissionsToolbar
            isReadOnly={props.isReadOnly}
            selectedRepoPerms={selectedRepoPerms}
            deSelectAll={() => setSelectedRepoPerms([])}
            allItems={filteredTeamRepoPerms}
            paginatedItems={paginatedTeamRepoPerms}
            onItemSelect={onSelectRepoPerm}
            page={page}
            setPage={setPage}
            perPage={perPage}
            setPerPage={setPerPage}
            search={search}
            setSearch={setSearch}
            searchOptions={[setRepoPermForTeamColumnNames.repoName]}
            isKebabOpen={isKebabOpen}
            setKebabOpen={setKebabOpen}
            updateModifiedRepoPerms={updateModifiedRepoPerms}
          >
            <Table aria-label="Selectable table" variant="compact">
              <Thead>
                <Tr>
                  <Th />
                  <Th>{setRepoPermForTeamColumnNames.repoName}</Th>
                  <Th>{setRepoPermForTeamColumnNames.permissions}</Th>
                  <Th>{setRepoPermForTeamColumnNames.lastUpdate}</Th>
                </Tr>
              </Thead>
              <Tbody>
                {paginatedTeamRepoPerms?.map((repoPerm, rowIndex) => (
                  <Tr key={rowIndex}>
                    <Td
                      select={{
                        rowIndex,
                        isDisabled: props.isReadOnly,
                        onSelect: (_event, isSelecting) =>
                          onSelectRepoPerm(repoPerm, rowIndex, isSelecting),
                        isSelected:
                          isItemSelected(repoPerm) || repoPerm.role !== 'none',
                      }}
                    />
                    <Td dataLabel={setRepoPermForTeamColumnNames.repoName}>
                      {repoPerm.repoName}
                    </Td>
                    <Td dataLabel={setRepoPermForTeamColumnNames.permissions}>
                      {props.isReadOnly ? (
                        repoPerm.role
                      ) : (
                        <SetRepoPermForTeamRoleDropDown
                          organizationName={props.organizationName}
                          teamName={props.teamName}
                          repoPerm={repoPerm}
                          updateModifiedRepoPerms={updateModifiedRepoPerms}
                          isItemSelected={isItemSelected(repoPerm)}
                          selectedVal={fetchRepoPermission(repoPerm)}
                        />
                      )}
                    </Td>
                    <Td dataLabel={setRepoPermForTeamColumnNames.lastUpdate}>
                      {formatDate(repoPerm.lastModified)}
                    </Td>
                  </Tr>
                ))}
              </Tbody>
            </Table>
          </SetRepoPermissionsToolbar>
        )}
      </ModalBody>
      <ModalFooter>
        {!props.isReadOnly && (
          <Button
            id="update-team-repo-permissions"
            key="confirm"
            variant="primary"
            onClick={setRepoPermForTeamHandler}
            form="modal-with-form-form"
            isDisabled={modifiedRepoPerms?.length === 0}
          >
            Update
          </Button>
        )}
        <Button
          id="update-team-repo-permissions-cancel"
          key="cancel"
          variant="link"
          onClick={props.handleModalToggle}
        >
          {props.isReadOnly ? 'Close' : 'Cancel'}
        </Button>
      </ModalFooter>
    </Modal>
  );
}

interface SetRepoPermissionForTeamModalProps {
  organizationName: string;
  teamName: string;
  isModalOpen: boolean;
  isReadOnly: boolean;
  handleModalToggle: () => void;
}
