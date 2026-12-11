import {renderHook, waitFor} from '@testing-library/react';
import {TestWrapper} from 'src/test-utils';
import {
  fetchPlans,
  fetchPrivateAllowed,
  fetchSubscription,
  Plan,
} from 'src/resources/BillingResource';
import {useUpgradePlan} from './UseUpgradePlan';
import {useQuayConfig} from './UseQuayConfig';

vi.mock('src/resources/BillingResource', () => ({
  fetchCard: vi.fn(),
  fetchPlans: vi.fn(),
  fetchPrivateAllowed: vi.fn(),
  fetchSubscription: vi.fn(),
  setSubscription: vi.fn(),
}));

vi.mock('./UseCurrentUser', () => ({
  useCurrentUser: vi.fn(() => ({user: {username: 'testuser'}})),
}));

vi.mock('./UseQuayConfig', () => ({
  useQuayConfig: vi.fn(),
}));

const freePlan: Plan = {
  stripeId: 'free',
  title: 'Free',
  price: 0,
  privateRepos: 0,
  audience: 'Individuals',
  deprecated: false,
  bus_features: false,
  free_trial_days: 0,
  superseded_by: null,
  plans_page_hidden: false,
};
const smallPlan: Plan = {
  stripeId: 'bus-small',
  title: 'Small',
  price: 1500,
  privateRepos: 5,
  audience: 'Organizations',
  deprecated: false,
  bus_features: true,
  free_trial_days: 14,
  superseded_by: null,
  plans_page_hidden: false,
};

describe('useUpgradePlan quota calculation', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    vi.mocked(useQuayConfig).mockReturnValue({
      features: {BILLING: true},
      config: {},
    } as unknown as ReturnType<typeof useQuayConfig>);
    vi.mocked(fetchSubscription).mockResolvedValue({
      plan: 'free',
    } as unknown as Awaited<ReturnType<typeof fetchSubscription>>);
    vi.mocked(fetchPrivateAllowed).mockResolvedValue({
      privateAllowed: false,
      privateCount: 0,
    });
  });

  it('does not throw when the plans catalog request fails', async () => {
    vi.mocked(fetchPlans).mockRejectedValue(new Error('plans unavailable'));
    const {result} = renderHook(() => useUpgradePlan('testorg', true), {
      wrapper: TestWrapper,
    });

    await waitFor(() => {
      expect(result.current.errorFetchingPlanData).toBeTruthy();
    });
    // An unknown catalog must not be reported as "no plan can hold your repos".
    expect(result.current.planRequired).toBeNull();
    expect(result.current.maxPrivateCountReached).toBe(false);
  });

  it('does not report a full quota while the plans catalog is still loading', async () => {
    // Never resolves: keeps the query on its [] placeholder for the whole test.
    vi.mocked(fetchPlans).mockReturnValue(new Promise<Plan[]>(() => undefined));
    const {result} = renderHook(() => useUpgradePlan('testorg', true), {
      wrapper: TestWrapper,
    });

    // Private-allowed resolves while the placeholder plans ([]) are in place.
    await waitFor(() => {
      expect(fetchPrivateAllowed).toHaveBeenCalled();
      expect(result.current.loading).toBeFalsy();
    });
    expect(result.current.maxPrivateCountReached).toBe(false);
    expect(result.current.planRequired).toBeNull();
  });

  it('exposes the catalog loading and error state', async () => {
    vi.mocked(fetchPlans).mockReturnValue(new Promise<Plan[]>(() => undefined));
    const pending = renderHook(() => useUpgradePlan('testorg', true), {
      wrapper: TestWrapper,
    });
    expect(pending.result.current.plansLoading).toBe(true);
    expect(pending.result.current.plansError).toBeNull();

    vi.mocked(fetchPlans).mockRejectedValue(new Error('plans unavailable'));
    const failed = renderHook(() => useUpgradePlan('otherorg', true), {
      wrapper: TestWrapper,
    });
    await waitFor(() => {
      expect(failed.result.current.plansError).toBeTruthy();
    });
    expect(failed.result.current.plansLoading).toBe(false);

    vi.mocked(fetchPlans).mockResolvedValue([freePlan, smallPlan]);
    const loaded = renderHook(() => useUpgradePlan('thirdorg', true), {
      wrapper: TestWrapper,
    });
    await waitFor(() => {
      expect(loaded.result.current.plansLoading).toBe(false);
    });
    expect(loaded.result.current.plans).toHaveLength(2);
    expect(loaded.result.current.plansError).toBeNull();
  });

  it('finds the plan that fits once the catalog loads', async () => {
    vi.mocked(fetchPlans).mockResolvedValue([freePlan, smallPlan]);
    const {result} = renderHook(() => useUpgradePlan('testorg', true), {
      wrapper: TestWrapper,
    });

    await waitFor(() => {
      expect(result.current.planRequired?.stripeId).toBe('bus-small');
    });
    expect(result.current.maxPrivateCountReached).toBe(false);
    expect(result.current.errorFetchingPlanData).toBeFalsy();
  });

  it('reports a full quota when no plan can hold the repositories', async () => {
    vi.mocked(fetchPlans).mockResolvedValue([freePlan, smallPlan]);
    vi.mocked(fetchPrivateAllowed).mockResolvedValue({
      privateAllowed: false,
      privateCount: 50,
    });
    const {result} = renderHook(() => useUpgradePlan('testorg', true), {
      wrapper: TestWrapper,
    });

    await waitFor(() => {
      expect(result.current.maxPrivateCountReached).toBe(true);
    });
    expect(result.current.planRequired).toBeUndefined();
  });
});
