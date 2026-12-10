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

describe('DeleteRepository toasts', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('shows a failure toast when the repository cannot be deleted', async () => {
    outcome.value = 'error';
    await confirmDelete();

    expect(screen.getByText('Failed to delete repository')).toBeVisible();
    expect(navigate).not.toHaveBeenCalled();
  });

  it('navigates away without a failure toast when the delete succeeds', async () => {
    outcome.value = 'success';
    await confirmDelete();

    expect(navigate).toHaveBeenCalledWith('/repository');
    expect(
      screen.queryByText('Failed to delete repository'),
    ).not.toBeInTheDocument();
  });
});
