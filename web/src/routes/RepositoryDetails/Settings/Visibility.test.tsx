import {render, screen, userEvent} from 'src/test-utils';
import Alerts from 'src/routes/Alerts';
import Visibility from './Visibility';
import type {RepositoryDetails} from 'src/resources/RepositoryResource';

const outcome = vi.hoisted(() => ({value: 'success' as 'success' | 'error'}));
const setVisibility = vi.hoisted(() => vi.fn());

vi.mock('src/hooks/UseQuayConfig', () => ({
  useQuayConfig: () => ({features: {BILLING: false}}),
}));

vi.mock('src/hooks/UseRepositoryVisibility', () => ({
  useRepositoryVisibility: () => ({
    setVisibility: (
      visibility: string,
      options: {onSuccess: () => void; onError: () => void},
    ) => {
      setVisibility(visibility);
      if (outcome.value === 'success') options.onSuccess();
      else options.onError();
    },
    loading: false,
    error: null,
  }),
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

function renderVisibility(isPublic: boolean) {
  render(
    <>
      <Visibility
        org="myorg"
        repo="myrepo"
        repoDetails={
          {is_public: isPublic, is_organization: true} as RepositoryDetails
        }
      />
      <Alerts />
    </>,
  );
}

describe('Visibility toasts', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    outcome.value = 'success';
  });

  it('confirms making a repository public', async () => {
    renderVisibility(false);
    await userEvent.click(screen.getByTestId('visibility-make-public-btn'));

    expect(setVisibility).toHaveBeenCalledWith('public');
    expect(
      screen.getByText('Repository visibility changed to public'),
    ).toBeVisible();
  });

  it('confirms making a repository private', async () => {
    renderVisibility(true);
    await userEvent.click(screen.getByTestId('visibility-make-private-btn'));

    expect(setVisibility).toHaveBeenCalledWith('private');
    expect(
      screen.getByText('Repository visibility changed to private'),
    ).toBeVisible();
  });

  it('reports a failure to change visibility', async () => {
    outcome.value = 'error';
    renderVisibility(false);
    await userEvent.click(screen.getByTestId('visibility-make-public-btn'));

    expect(
      screen.getByText('Failed to change repository visibility'),
    ).toBeVisible();
    expect(
      screen.queryByText('Repository visibility changed to public'),
    ).not.toBeInTheDocument();
  });
});
