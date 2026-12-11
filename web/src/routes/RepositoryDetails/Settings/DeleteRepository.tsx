import {
  Alert,
  AlertActionCloseButton,
  Button,
  Modal,
  ModalBody,
  ModalFooter,
  ModalHeader,
  ModalVariant,
  TextInput,
} from '@patternfly/react-core';
import {useState} from 'react';
import {useNavigate} from 'react-router-dom';
import Conditional from 'src/components/empty/Conditional';
import {useDeleteRepositories} from 'src/hooks/UseDeleteRepositories';
import {AlertVariant, useUI} from 'src/contexts/UIContext';

export default function DeleteRepository({org, repo}: DeleteRepositoryProps) {
  const [isModalOpen, setIsModalOpen] = useState<boolean>(false);
  const [repoNameInput, setRepoNameInput] = useState<string>('');
  const [isError, setIsError] = useState<boolean>(false);
  const navigate = useNavigate();
  const {addAlert} = useUI();
  const {deleteRepositories} = useDeleteRepositories({
    onSuccess: () => {
      navigate('/repository');
    },
    onError: () => {
      setIsError(true);
      addAlert({
        variant: AlertVariant.Failure,
        title: 'Failed to delete repository',
      });
    },
  });

  return (
    <>
      <Modal
        variant={ModalVariant.small}
        id="delete-repository-modal"
        isOpen={isModalOpen}
        onClose={() => setIsModalOpen(false)}
      >
        <ModalHeader title="Delete Repository?" />
        <ModalBody>
          <Conditional if={isError}>
            <Alert
              isInline
              variant="danger"
              title="Unable to delete repository"
              actionClose={
                <AlertActionCloseButton onClose={() => setIsError(false)} />
              }
            />
          </Conditional>
          <Alert
            isInline
            variant="danger"
            title={`You are requesting to delete the repository ${org}/${repo}. This action is non-reversable.`}
            style={{marginBottom: '1em'}}
          />
          <div>
            You must type {org}/{repo} below to confirm deletion:
          </div>
          <TextInput
            value={repoNameInput}
            type="text"
            onChange={(_event, value) => setRepoNameInput(value.trim())}
            aria-label="repo-delete-name-input"
            placeholder="Enter repository here"
            data-testid="delete-repository-confirm-input"
          />
        </ModalBody>
        <ModalFooter>
          <Button
            key="confirm"
            variant="danger"
            data-testid="delete-repository-confirm-btn"
            isDisabled={`${org}/${repo}` != repoNameInput}
            onClick={() => deleteRepositories([{namespace: org, name: repo}])}
          >
            Delete
          </Button>
          <Button
            key="cancel"
            variant="link"
            data-testid="delete-repository-cancel-btn"
            onClick={() => {
              setIsModalOpen(!isModalOpen);
            }}
          >
            Cancel
          </Button>
        </ModalFooter>
      </Modal>
      <Alert
        isInline
        variant="danger"
        title="Deleting a repository cannot be undone. Here be dragons!"
        style={{marginBottom: '1em'}}
      />
      <Button
        variant="danger"
        data-testid="delete-repository-btn"
        onClick={() => setIsModalOpen(true)}
      >
        Delete Repository
      </Button>
    </>
  );
}

interface DeleteRepositoryProps {
  org: string;
  repo: string;
}
