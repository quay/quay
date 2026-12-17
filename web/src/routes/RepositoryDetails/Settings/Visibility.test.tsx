import {useState} from 'react';
import {act} from '@testing-library/react';
import {render, screen, userEvent} from 'src/test-utils';
import Alerts from 'src/routes/Alerts';
import Visibility from './Visibility';
import {setRepositoryVisibility} from 'src/resources/RepositoryResource';
import type {RepositoryDetails} from 'src/resources/RepositoryResource';

vi.mock('src/resources/RepositoryResource', () => ({
  setRepositoryVisibility: vi.fn(),
}));

vi.mock('src/hooks/UseQuayConfig', () => ({
  useQuayConfig: () => ({features: {BILLING: false}}),
}));

vi.mock('src/hooks/UseUpgradePlan', () => ({
  useUpgradePlan: () => ({
    upgrade: vi.fn(),
    planRequired: null,
    maxPrivateCountReached: false,
    loading: false,
    errorFetchingPlanData: null,
    errorUpdatingSubscription: null,
    reset: vi.fn(),
  }),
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

// Mimics Settings.tsx, which renders only the active tab's content, so
// choosing another tab unmounts Visibility while a request is in flight.
function Harness({isPublic}: {isPublic: boolean}) {
  const [onVisibilityTab, setOnVisibilityTab] = useState(true);
  return (
    <>
      <button onClick={() => setOnVisibilityTab(false)}>other tab</button>
      {onVisibilityTab && (
        <Visibility
          org="myorg"
          repo="myrepo"
          repoDetails={
            {is_public: isPublic, is_organization: true} as RepositoryDetails
          }
        />
      )}
      <Alerts />
    </>
  );
}

describe('Visibility outcome toasts', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('confirms making a repository public', async () => {
    vi.mocked(setRepositoryVisibility).mockResolvedValue(undefined);
    render(<Harness isPublic={false} />);
    await userEvent.click(screen.getByTestId('visibility-make-public-btn'));

    expect(setRepositoryVisibility).toHaveBeenCalledWith(
      'myorg',
      'myrepo',
      'public',
    );
    expect(
      await screen.findByText('Repository visibility changed to public'),
    ).toBeVisible();
  });

  it('shows a failure inline, not as an alert, while the tab is still open', async () => {
    // The settings tab is still on screen, so the error belongs in the page.
    vi.mocked(setRepositoryVisibility).mockRejectedValue(new Error('nope'));
    render(<Harness isPublic={false} />);
    await userEvent.click(screen.getByTestId('visibility-make-public-btn'));

    expect(
      await screen.findByText('Unable to change repository visibility'),
    ).toBeVisible();
    expect(
      screen.queryByText('Failed to change repository visibility'),
    ).not.toBeInTheDocument();
    expect(
      screen.queryByText('Repository visibility changed to public'),
    ).not.toBeInTheDocument();
  });

  it('still confirms success after switching tabs before the request finishes', async () => {
    const request = deferred();
    vi.mocked(setRepositoryVisibility).mockReturnValue(request.promise);
    render(<Harness isPublic={true} />);
    await userEvent.click(screen.getByTestId('visibility-make-private-btn'));

    await userEvent.click(screen.getByRole('button', {name: 'other tab'}));
    expect(screen.queryByTestId('visibility-make-private-btn')).toBeNull();
    await act(async () => request.resolve());

    expect(
      await screen.findByText('Repository visibility changed to private'),
    ).toBeVisible();
  });

  it('still reports a failure after switching tabs before the request finishes', async () => {
    const request = deferred();
    vi.mocked(setRepositoryVisibility).mockReturnValue(request.promise);
    render(<Harness isPublic={false} />);
    await userEvent.click(screen.getByTestId('visibility-make-public-btn'));

    await userEvent.click(screen.getByRole('button', {name: 'other tab'}));
    await act(async () => request.reject(new Error('nope')));

    expect(
      await screen.findByText('Failed to change repository visibility'),
    ).toBeVisible();
  });
});
