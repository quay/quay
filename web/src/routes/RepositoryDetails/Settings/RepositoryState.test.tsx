import {render, screen, userEvent} from 'src/test-utils';
import Alerts from 'src/routes/Alerts';
import {RepositoryStateForm} from './RepositoryState';
import type {RepositoryDetails} from 'src/resources/RepositoryResource';

const outcome = vi.hoisted(() => ({value: 'success' as 'success' | 'error'}));
const setState = vi.hoisted(() => vi.fn());

vi.mock('src/hooks/UseRepositoryState', () => ({
  useRepositoryState: () => ({
    setState: (
      state: string,
      options: {onSuccess: () => void; onError: () => void},
    ) => {
      setState(state);
      if (outcome.value === 'success') options.onSuccess();
      else options.onError();
    },
    loading: false,
  }),
}));

async function changeStateToMirror() {
  render(
    <>
      <RepositoryStateForm
        org="myorg"
        repo="myrepo"
        repoDetails={{state: 'NORMAL'} as RepositoryDetails}
      />
      <Alerts />
    </>,
  );
  await userEvent.click(screen.getByLabelText('Mirror'));
  await userEvent.click(screen.getByRole('button', {name: 'Submit'}));
}

describe('RepositoryStateForm toasts', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    outcome.value = 'success';
  });

  it('confirms a repository state change', async () => {
    await changeStateToMirror();

    expect(setState).toHaveBeenCalledWith('MIRROR');
    expect(screen.getByText('Repository state updated')).toBeVisible();
  });

  it('reports a failure to change the repository state', async () => {
    outcome.value = 'error';
    await changeStateToMirror();

    expect(screen.getByText('Failed to update repository state')).toBeVisible();
    expect(
      screen.queryByText('Repository state updated'),
    ).not.toBeInTheDocument();
  });
});
