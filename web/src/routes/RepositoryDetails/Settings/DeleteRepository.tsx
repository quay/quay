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

export default function DeleteRepository({org, repo}: DeleteRepositoryProps) {
  const [isModalOpen, setIsModalOpen] = useState<boolean>(false);
  const [repoNameInput, setRepoNameInput] = useState<string>('');
  const [isError, setIsError] = useState<boolean>(false);
  const navigate = useNavigate();
  const {deleteRepositories} = useDeleteRepositories({
    onSuccess: () => {
      // The shell clears alerts on every route change, so an alert raised here
      // would be wiped. The list page shows the confirmation from this state.
      navigate('/repository', {state: {deletedRepository: `${org}/${repo}`}});
    },
    onError: () => {
      // The modal is still open and shows the failure inline (see isError).
      setIsError(true);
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
