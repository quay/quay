import {render, screen} from 'src/test-utils';
import SettingsTab from './SettingsTab';
import type {IOAuthApplication} from 'src/resources/OAuthApplicationTypes';

const mockUseNamespaceReadOnly = vi.hoisted(() => vi.fn(() => false));

vi.mock('src/hooks/UseNamespaceReadOnly', () => ({
  useNamespaceReadOnly: mockUseNamespaceReadOnly,
}));

vi.mock('src/hooks/UseOAuthApplications', () => ({
  useUpdateOAuthApplication: () => ({
    updateOAuthApplication: vi.fn(),
    isUpdating: false,
    error: null,
  }),
}));

const application = {
  name: 'test-app',
  client_id: 'client1',
  client_secret: 'secret',
  redirect_uri: 'https://example.com/callback',
  application_uri: 'https://example.com',
  avatar_email: '',
  description: 'Test',
} as unknown as IOAuthApplication;

describe('SettingsTab', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    mockUseNamespaceReadOnly.mockReturnValue(false);
  });

  it('disables update button for readonly superuser', () => {
    mockUseNamespaceReadOnly.mockReturnValue(true);
    render(
      <SettingsTab
        application={application}
        orgName="myorg"
        onSuccess={vi.fn()}
      />,
    );
    expect(screen.getByTestId('update-application-button')).toBeDisabled();
  });

  it('renders update button for non-readonly user', () => {
    render(
      <SettingsTab
        application={application}
        orgName="myorg"
        onSuccess={vi.fn()}
      />,
    );
    expect(screen.getByTestId('update-application-button')).toBeInTheDocument();
  });
});
