import {render, screen, userEvent} from 'src/test-utils';
import {MemoryRouter} from 'react-router-dom';
import CreateOrganization from './CreateOrganization';
import {useQuayConfigWithLoading} from 'src/hooks/UseQuayConfig';
import {useCreateOrganization} from 'src/hooks/UseCreateOrganization';

vi.mock('src/hooks/UseCurrentUser', () => ({
  useCurrentUser: vi.fn(() => ({user: {username: 'admin', anonymous: false}})),
}));

vi.mock('src/hooks/UseQuayConfig', () => ({
  useQuayConfigWithLoading: vi.fn(),
}));

vi.mock('src/hooks/UseCreateOrganization', () => ({
  useCreateOrganization: vi.fn(),
}));

const refetchConfig = vi.fn();

const plan = {
  stripeId: 'bus-micro-2018',
  title: 'Micro',
  price: 3000,
  privateRepos: 10,
  audience: 'Organizations',
  deprecated: false,
  bus_features: true,
  free_trial_days: 0,
  superseded_by: null,
  plans_page_hidden: false,
};

type ConfigState = {config?: unknown; isLoading?: boolean; error?: unknown};

function renderPage(state: ConfigState) {
  vi.mocked(useQuayConfigWithLoading).mockReturnValue({
    config: state.config,
    isLoading: state.isLoading ?? false,
    error: state.error ?? null,
    refetch: refetchConfig,
  } as unknown as ReturnType<typeof useQuayConfigWithLoading>);
  return render(
    <MemoryRouter>
      <CreateOrganization />
    </MemoryRouter>,
  );
}

async function typeName(name: string) {
  await userEvent.type(screen.getByLabelText(/Organization Name/), name);
}

const submitButton = () =>
  screen.getByRole('button', {name: /Create organization|Create and continue/});

describe('CreateOrganization', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    vi.mocked(useCreateOrganization).mockReturnValue({
      plans: {
        data: [plan],
        isLoading: false,
        isError: false,
        isFetching: false,
        refetch: vi.fn(),
      },
      creation: {data: undefined, mutateAsync: vi.fn()},
      checkout: {data: undefined, mutateAsync: vi.fn()},
    } as unknown as ReturnType<typeof useCreateOrganization>);
  });

  it('cannot be submitted while the Quay config is still loading', async () => {
    // Otherwise billing looks disabled and the org is created without a plan.
    renderPage({isLoading: true});
    await typeName('myorg');

    expect(submitButton()).toBeDisabled();
  });

  it('offers a retry and blocks submission when the Quay config fails to load', async () => {
    renderPage({error: new Error('config unavailable')});
    await typeName('myorg');

    expect(submitButton()).toBeDisabled();
    expect(screen.getByText('Unable to load Quay configuration')).toBeVisible();
    await userEvent.click(
      screen.getByRole('button', {name: 'Retry loading configuration'}),
    );
    expect(refetchConfig).toHaveBeenCalledTimes(1);
  });

  it('keeps plan selection optional and allows submission when billing is off', async () => {
    renderPage({config: {features: {BILLING: false}}});
    await typeName('myorg');

    expect(screen.queryByText(/organization's plan/i)).not.toBeInTheDocument();
    expect(submitButton()).toBeEnabled();
  });

  it('requires a plan once the config reports billing is on', async () => {
    renderPage({config: {features: {BILLING: true}}});
    await typeName('myorg');

    expect(submitButton()).toBeDisabled();
    await userEvent.click(screen.getByLabelText('Choose Micro'));
    expect(submitButton()).toBeEnabled();
  });
});
