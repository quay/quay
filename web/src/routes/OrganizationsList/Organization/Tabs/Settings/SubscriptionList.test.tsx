import {render, screen} from 'src/test-utils';
import {MemoryRouter} from 'react-router-dom';
import {SubscriptionList} from './SubscriptionList';
import {useMarketplaceSubscriptions} from 'src/hooks/UseMarketplaceSubscriptions';

vi.mock('src/hooks/UseCurrentUser', () => ({
  useCurrentUser: vi.fn(() => ({user: {username: 'testuser'}})),
}));

vi.mock('src/hooks/UseOrganization', () => ({
  useOrganization: vi.fn(() => ({organization: {is_admin: true}})),
}));

vi.mock('src/hooks/UseMarketplaceSubscriptions', () => ({
  useMarketplaceSubscriptions: vi.fn(),
}));

vi.mock('src/components/modals/OrgSubscriptionModal', () => ({
  default: () => null,
}));

vi.mock('./BillingBreadcrumb', () => ({
  BillingBreadcrumb: () => null,
}));

const orgSubscription = {
  id: 'binding-1',
  subscription_id: 'sub-org-1',
  sku: 'MW01885',
  quantity: 1,
  metadata: {privateRepos: 5},
};
const attachableSubscription = {
  id: 'sub-user-1',
  sku: 'MW01885',
  quantity: 1,
  assigned_to_org: null,
  metadata: {privateRepos: 5},
};

function mockSubscriptions(
  overrides: Partial<ReturnType<typeof useMarketplaceSubscriptions>>,
) {
  vi.mocked(useMarketplaceSubscriptions).mockReturnValue({
    userSubscriptions: [],
    orgSubscriptions: [orgSubscription],
    enabled: true,
    loading: false,
    error: false,
    userSubscriptionsLoading: false,
    userSubscriptionsError: false,
    ...overrides,
  } as ReturnType<typeof useMarketplaceSubscriptions>);
}

function renderList() {
  return render(
    <MemoryRouter>
      <SubscriptionList organizationName="myorg" />
    </MemoryRouter>,
  );
}

describe('SubscriptionList', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('keeps the organization subscriptions and Remove available when the personal lookup fails', () => {
    // An org admin with no linked Customer Portal account: /user/marketplace
    // fails, but the organization still has valid bindings.
    mockSubscriptions({userSubscriptionsError: true});
    renderList();

    expect(screen.getByTestId('subscription-row-sub-org-1')).toBeVisible();
    expect(
      screen.queryByText(/Unable to load subscriptions/),
    ).not.toBeInTheDocument();
    expect(
      screen.getByRole('button', {name: 'Remove subscriptions'}),
    ).toBeEnabled();
    // Nothing to attach without a personal subscription list.
    expect(
      screen.getByRole('button', {name: 'Attach subscriptions'}),
    ).toBeDisabled();
    // ...and the page says why, without hiding the organization rows.
    expect(
      screen.getByText('Unable to load your Customer Portal subscriptions'),
    ).toBeVisible();
  });

  it('does not warn about the personal lookup when it succeeded', () => {
    mockSubscriptions({userSubscriptions: [attachableSubscription]});
    renderList();

    expect(
      screen.queryByText('Unable to load your Customer Portal subscriptions'),
    ).not.toBeInTheDocument();
  });

  it('enables Attach once the personal subscriptions have loaded', () => {
    mockSubscriptions({userSubscriptions: [attachableSubscription]});
    renderList();

    expect(
      screen.getByRole('button', {name: 'Attach subscriptions'}),
    ).toBeEnabled();
  });

  it('keeps Attach disabled while the personal subscriptions are still loading', () => {
    mockSubscriptions({
      userSubscriptions: [attachableSubscription],
      userSubscriptionsLoading: true,
    });
    renderList();

    expect(
      screen.getByRole('button', {name: 'Attach subscriptions'}),
    ).toBeDisabled();
  });

  it('shows the error state when the organization subscriptions fail to load', () => {
    mockSubscriptions({error: true, orgSubscriptions: []});
    renderList();

    expect(
      screen.getByText('Unable to load subscriptions. Please try again later.'),
    ).toBeVisible();
    expect(
      screen.getByRole('button', {name: 'Remove subscriptions'}),
    ).toBeDisabled();
  });
});
