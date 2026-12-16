import {renderHook, waitFor} from '@testing-library/react';
import {TestWrapper} from 'src/test-utils';
import {fetchInvoices} from 'src/resources/BillingResource';
import {useInvoices} from './UseInvoices';
import {useQuayConfig} from './UseQuayConfig';

vi.mock('src/resources/BillingResource', () => ({
  fetchInvoices: vi.fn(),
}));

vi.mock('./UseQuayConfig', () => ({
  useQuayConfig: vi.fn(),
}));

describe('useInvoices', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    vi.mocked(useQuayConfig).mockReturnValue({
      features: {BILLING: true},
    } as unknown as ReturnType<typeof useQuayConfig>);
  });

  it('fetches the organization invoices', async () => {
    vi.mocked(fetchInvoices).mockResolvedValue([
      {id: 'in_1'},
    ] as unknown as Awaited<ReturnType<typeof fetchInvoices>>);
    const {result} = renderHook(() => useInvoices('myorg', true), {
      wrapper: TestWrapper,
    });

    await waitFor(() => expect(result.current.isLoading).toBe(false));
    expect(fetchInvoices).toHaveBeenCalledWith('myorg');
    expect(result.current.invoices).toHaveLength(1);
  });

  it('does not request invoices when disabled, and does not report loading', async () => {
    const {result} = renderHook(() => useInvoices('someuser', false, false), {
      wrapper: TestWrapper,
    });

    expect(result.current.isLoading).toBe(false);
    expect(result.current.invoices).toEqual([]);
    expect(fetchInvoices).not.toHaveBeenCalled();
  });
});
