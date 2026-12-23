import {useState} from 'react';
import {act} from '@testing-library/react';
import {render, screen, userEvent} from 'src/test-utils';
import Alerts from 'src/routes/Alerts';
import {RepositoryStateForm} from './RepositoryState';
import {setRepositoryState} from 'src/resources/RepositoryResource';
import type {RepositoryDetails} from 'src/resources/RepositoryResource';

vi.mock('src/resources/RepositoryResource', () => ({
  setRepositoryState: vi.fn(),
}));

function deferred() {
  let resolve!: () => void;
  let reject!: (error: Error) => void;
  const promise = new Promise<void>((res, rej) => {
    resolve = res;
    reject = rej;
  });
  return {promise, resolve, reject};
}

// Mimics Settings.tsx, which renders only the active tab's content.
function Harness() {
  const [onStateTab, setOnStateTab] = useState(true);
  return (
    <>
      <button onClick={() => setOnStateTab(false)}>other tab</button>
      {onStateTab && (
        <RepositoryStateForm
          org="myorg"
          repo="myrepo"
          repoDetails={{state: 'NORMAL'} as RepositoryDetails}
        />
      )}
      <Alerts />
    </>
  );
}

async function submitMirror() {
  await userEvent.click(screen.getByLabelText('Mirror'));
  await userEvent.click(screen.getByRole('button', {name: 'Submit'}));
}

describe('RepositoryStateForm outcome toasts', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('confirms a repository state change', async () => {
    vi.mocked(setRepositoryState).mockResolvedValue(undefined);
    render(<Harness />);
    await submitMirror();

    expect(setRepositoryState).toHaveBeenCalledWith(
      'myorg',
      'myrepo',
      'MIRROR',
    );
    expect(await screen.findByText('Repository state updated')).toBeVisible();
  });

  it('shows a failure inline, not as an alert, while the form is still open', async () => {
    // The form is still on screen, so the error belongs in the form.
    vi.mocked(setRepositoryState).mockRejectedValue(new Error('nope'));
    render(<Harness />);
    await submitMirror();

    expect(
      await screen.findByText('Unable to update repository state'),
    ).toBeVisible();
    expect(
      screen.queryByText('Failed to update repository state'),
    ).not.toBeInTheDocument();
    expect(
      screen.queryByText('Repository state updated'),
    ).not.toBeInTheDocument();
  });

  it('still confirms success after switching tabs before the request finishes', async () => {
    const request = deferred();
    vi.mocked(setRepositoryState).mockReturnValue(request.promise);
    render(<Harness />);
    await submitMirror();

    await userEvent.click(screen.getByRole('button', {name: 'other tab'}));
    expect(screen.queryByRole('button', {name: 'Submit'})).toBeNull();
    await act(async () => request.resolve());

    expect(await screen.findByText('Repository state updated')).toBeVisible();
  });

  it('still reports a failure after switching tabs before the request finishes', async () => {
    const request = deferred();
    vi.mocked(setRepositoryState).mockReturnValue(request.promise);
    render(<Harness />);
    await submitMirror();

    await userEvent.click(screen.getByRole('button', {name: 'other tab'}));
    await act(async () => request.reject(new Error('nope')));

    expect(
      await screen.findByText('Failed to update repository state'),
    ).toBeVisible();
  });
});
