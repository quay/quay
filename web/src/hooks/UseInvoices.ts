import {useQuery} from '@tanstack/react-query';
import {Invoice, fetchInvoices} from 'src/resources/BillingResource';
import {useQuayConfig} from './UseQuayConfig';

/**
 * @param enabled Set to false to skip the request, e.g. when the personal
 *   invoices endpoint would return a different user's data than `namespace`.
 */
export function useInvoices(namespace: string, isOrg: boolean, enabled = true) {
  const config = useQuayConfig();
  const active = !!config?.features?.BILLING && enabled;
  const {data, isInitialLoading, isPlaceholderData, isError} = useQuery<
    Invoice[]
  >(['invoices', namespace], () => fetchInvoices(isOrg ? namespace : null), {
    enabled: active,
    placeholderData: [],
    retry: false,
  });
  return {
    invoices: data ?? [],
    isLoading: active && (isInitialLoading || isPlaceholderData),
    isError,
  };
}
