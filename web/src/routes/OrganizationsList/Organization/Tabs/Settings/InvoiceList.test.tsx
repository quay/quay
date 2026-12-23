import {render, screen} from 'src/test-utils';
import {MemoryRouter} from 'react-router-dom';
import {InvoiceList} from './InvoiceList';
import {useInvoices} from 'src/hooks/UseInvoices';
import {useOrganization} from 'src/hooks/UseOrganization';
import {useCurrentUser} from 'src/hooks/UseCurrentUser';

vi.mock('src/hooks/UseInvoices', () => ({
  useInvoices: vi.fn(),
}));

vi.mock('src/hooks/UseOrganization', () => ({
  useOrganization: vi.fn(),
}));

vi.mock('src/hooks/UseCurrentUser', () => ({
  useCurrentUser: vi.fn(),
}));

vi.mock('./BillingBreadcrumb', () => ({
  BillingBreadcrumb: () => null,
}));

const invoice = {
  id: 'in_1',
  date: 1700000000,
  period_start: 1700000000,
  period_end: 1702592000,
  total: 1500,
  paid: true,
};

function setup({
  isUserOrganization,
  signedInUser,
  userLoading = false,
}: {
  isUserOrganization: boolean;
  signedInUser: string | null;
  userLoading?: boolean;
}) {
  vi.mocked(useOrganization).mockReturnValue({
    isUserOrganization,
  } as ReturnType<typeof useOrganization>);
  vi.mocked(useCurrentUser).mockReturnValue({
    user: signedInUser ? {username: signedInUser} : undefined,
    loading: userLoading,
  } as unknown as ReturnType<typeof useCurrentUser>);
  vi.mocked(useInvoices).mockReturnValue({
    invoices: [invoice],
    isLoading: false,
    isError: false,
  } as unknown as ReturnType<typeof useInvoices>);
}

function renderList(organizationName: string) {
  return render(
    <MemoryRouter>
      <InvoiceList organizationName={organizationName} />
    </MemoryRouter>,
  );
}

const lastEnabledArg = () =>
  vi.mocked(useInvoices).mock.calls.at(-1)?.[2] as boolean | undefined;

describe('InvoiceList', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it("does not request or show invoices for another user's account", () => {
    // /api/v1/user/invoices returns the signed-in user's invoices, so a
    // superuser viewing someone else must not query it.
    setup({isUserOrganization: true, signedInUser: 'admin'});
    renderList('otheruser');

    expect(lastEnabledArg()).toBe(false);
    expect(
      screen.getByText(
        'Billing information is only available for your own account.',
      ),
    ).toBeVisible();
    expect(screen.queryByLabelText('Invoice list')).not.toBeInTheDocument();
  });

  it("shows the signed-in user's invoices on their own account", () => {
    setup({isUserOrganization: true, signedInUser: 'admin'});
    renderList('admin');

    expect(lastEnabledArg()).toBe(true);
    expect(screen.getByLabelText('Invoice list')).toBeVisible();
  });

  it('queries organization invoices regardless of the signed-in user', () => {
    setup({isUserOrganization: false, signedInUser: 'admin'});
    renderList('myorg');

    expect(lastEnabledArg()).toBe(true);
    expect(screen.getByLabelText('Invoice list')).toBeVisible();
  });

  it('offers a receipt download only for paid invoices, as the legacy UI does', () => {
    setup({isUserOrganization: false, signedInUser: 'admin'});
    vi.mocked(useInvoices).mockReturnValue({
      invoices: [invoice, {...invoice, id: 'in_unpaid', paid: false}],
      isLoading: false,
      isError: false,
    } as unknown as ReturnType<typeof useInvoices>);
    renderList('myorg');

    expect(
      screen.getByRole('link', {name: 'Download invoice in_1 as PDF'}),
    ).toBeVisible();
    expect(
      screen.queryByRole('link', {name: 'Download invoice in_unpaid as PDF'}),
    ).not.toBeInTheDocument();
    expect(screen.getByText('Available after payment')).toBeVisible();
  });

  it('waits for the signed-in user before deciding, without a wrong state', () => {
    setup({isUserOrganization: true, signedInUser: null, userLoading: true});
    renderList('admin');

    expect(lastEnabledArg()).toBe(false);
    expect(
      screen.queryByText(
        'Billing information is only available for your own account.',
      ),
    ).not.toBeInTheDocument();
    expect(screen.queryByText('No invoices')).not.toBeInTheDocument();
  });
});
