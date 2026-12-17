import {MemoryRouter} from 'react-router-dom';
import {render, screen, userEvent} from 'src/test-utils';
import Alerts from 'src/routes/Alerts';
import DeleteRepository from './DeleteRepository';

const outcome = vi.hoisted(() => ({value: 'error' as 'error' | 'success'}));
const navigate = vi.hoisted(() => vi.fn());

vi.mock('react-router-dom', async (importOriginal) => ({
  ...(await importOriginal<typeof import('react-router-dom')>()),
  useNavigate: () => navigate,
}));

vi.mock('src/hooks/UseDeleteRepositories', () => ({
  useDeleteRepositories: ({
    onSuccess,
    onError,
  }: {
    onSuccess: () => void;
    onError: () => void;
  }) => ({
    deleteRepositories: () =>
      outcome.value === 'error' ? onError() : onSuccess(),
  }),
}));

async function confirmDelete() {
  render(
    <MemoryRouter>
      <DeleteRepository org="myorg" repo="myrepo" />
      <Alerts />
    </MemoryRouter>,
  );
  await userEvent.click(screen.getByTestId('delete-repository-btn'));
  await userEvent.type(
    screen.getByTestId('delete-repository-confirm-input'),
    'myorg/myrepo',
  );
  await userEvent.click(screen.getByTestId('delete-repository-confirm-btn'));
}

describe('DeleteRepository outcomes', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('shows a failure inline in the open modal, not as an alert', async () => {
    outcome.value = 'error';
    await confirmDelete();

    expect(screen.getByText('Unable to delete repository')).toBeVisible();
    expect(
      screen.queryByText('Failed to delete repository'),
    ).not.toBeInTheDocument();
    expect(navigate).not.toHaveBeenCalled();
  });

  it('returns to the repository list and tells it which repository was deleted', async () => {
    // The standalone shell clears alerts on every route change, so the list
    // page shows the confirmation itself from the navigation state.
    outcome.value = 'success';
    await confirmDelete();

    expect(navigate).toHaveBeenCalledWith('/repository', {
      state: {deletedRepository: 'myorg/myrepo'},
    });
    expect(
      screen.queryByText('Unable to delete repository'),
    ).not.toBeInTheDocument();
  });
});
