import {render, screen} from 'src/test-utils';
import {BillingInformation} from './BillingInformation';
import {MemoryRouter} from 'react-router-dom';
import {fetchMarketplaceSubscriptions} from 'src/resources/BillingResource';
import {useUpgradePlan} from 'src/hooks/UseUpgradePlan';

vi.mock('src/hooks/UseCurrentUser', () => ({
  useCurrentUser: vi.fn(() => ({
    user: {
      username: 'testuser',
      invoice_email: false,
      invoice_email_address: '',
    },
  })),
  useUpdateUser: vi.fn(() => ({
    updateUser: vi.fn(),
    loading: false,
    error: null,
  })),
}));

vi.mock('src/hooks/UseOrganization', () => ({
  useOrganization: vi.fn(() => ({
    organization: {
      invoice_email: false,
      invoice_email_address: '',
    },
    isUserOrganization: false,
    loading: false,
  })),
}));

vi.mock('src/hooks/UseOrganizationSettings', () => ({
  useOrganizationSettings: vi.fn(() => ({updateOrgSettings: vi.fn()})),
}));

vi.mock('src/hooks/UseUpgradePlan', () => ({
  useUpgradePlan: vi.fn(() => ({
    currentPlan: {plan: 'free', usedPrivateRepos: 0},
    privateAllowed: false,
    privateCount: 0,
    upgrade: vi.fn(),
  })),
}));

vi.mock('src/hooks/UseRepositories', () => ({
  useRepositories: vi.fn(() => ({totalResults: 0})),
}));

vi.mock('src/hooks/UseQuayConfig', () => ({
  useQuayConfig: vi.fn(() => ({
    features: {BILLING: true, RH_MARKETPLACE: false},
  })),
}));

vi.mock('src/resources/BillingResource', () => ({
  fetchCard: vi.fn().mockResolvedValue(null),
  fetchInvoices: vi.fn().mockResolvedValue([]),
  createCardSetupSession: vi.fn(),
  fetchMarketplaceSubscriptions: vi.fn(),
  setMarketplaceOrgAttachment: vi.fn(),
  setMarketplaceOrgRemoval: vi.fn(),
}));

const defaultPlanState = {
  currentPlan: {plan: 'free', usedPrivateRepos: 0},
  privateAllowed: false,
  privateCount: 0,
  upgrade: vi.fn(),
} as unknown as ReturnType<typeof useUpgradePlan>;

const tenRepoPlan = {
  stripeId: 'bus-small',
  title: 'Small',
  price: 1500,
  privateRepos: 10,
  deprecated: false,
  bus_features: true,
};

function renderBillingInformation() {
  return render(
    <MemoryRouter
      initialEntries={[
        '/organization/testorg?tab=Settings&settingsTab=billinginformation',
      ]}
    >
      <BillingInformation organizationName="testorg" />
    </MemoryRouter>,
  );
}

describe('BillingInformation', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    vi.mocked(useUpgradePlan).mockReturnValue(defaultPlanState);
  });

  it('shows the plan limit, not current usage, as private repository capacity', () => {
    // `/private` reports usage in privateCount (2 used); the limit is the plan's 10.
    vi.mocked(useUpgradePlan).mockReturnValue({
      ...defaultPlanState,
      currentPlan: {plan: 'bus-small', usedPrivateRepos: 2},
      privateCount: 2,
      plans: [tenRepoPlan],
      plansLoading: false,
      plansError: null,
    } as unknown as ReturnType<typeof useUpgradePlan>);

    renderBillingInformation();

    expect(screen.getByText('2 of 10 private repositories used')).toBeVisible();
    expect(screen.getByRole('progressbar')).toHaveAttribute(
      'aria-valuenow',
      '20',
    );
  });

  it('does not show a full usage bar when the plans catalog failed to load', () => {
    vi.mocked(useUpgradePlan).mockReturnValue({
      ...defaultPlanState,
      currentPlan: {plan: 'bus-small', usedPrivateRepos: 2},
      privateCount: 2,
      plans: [],
      plansLoading: false,
      plansError: new Error('plans unavailable'),
    } as unknown as ReturnType<typeof useUpgradePlan>);

    renderBillingInformation();

    expect(screen.getByText('Unable to load usage information.')).toBeVisible();
    expect(screen.queryByRole('progressbar')).not.toBeInTheDocument();
    expect(screen.queryByText(/private repositories used/)).toBeNull();
  });

  it('renders when billing is enabled and marketplace is disabled', () => {
    render(
      <MemoryRouter
        initialEntries={[
          '/organization/testorg?tab=Settings&settingsTab=billinginformation',
        ]}
      >
        <BillingInformation organizationName="testorg" />
      </MemoryRouter>,
    );

    expect(screen.getByRole('heading', {name: 'Invoices'})).toBeVisible();
    expect(
      screen.getByRole('button', {name: 'Invoice settings'}),
    ).toBeVisible();
    expect(
      screen.queryByTestId('billing-invoice-email'),
    ).not.toBeInTheDocument();
    expect(fetchMarketplaceSubscriptions).not.toHaveBeenCalled();
  });
});
