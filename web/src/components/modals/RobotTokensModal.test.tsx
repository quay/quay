import {render, screen} from '@testing-library/react';
import RobotTokensModal from './RobotTokensModal';

const configMocks = vi.hoisted(() => ({
  available: true,
  robotAPITokensEnabled: true,
  superusersFullAccess: true as boolean | undefined,
}));

type MockUser = {
  username: string;
  organizations?: Array<{name: string; is_org_admin?: boolean}>;
  global_readonly_super_user?: boolean;
};

const userMocks = vi.hoisted(
  (): {
    user: MockUser | undefined;
    loading: boolean;
    canModifyAsSuperuser: boolean;
  } => ({
    user: {
      username: 'example',
      organizations: [],
    },
    loading: false,
    canModifyAsSuperuser: false,
  }),
);

const robotAPITokensTab = vi.hoisted(() => vi.fn(() => <div>API tokens</div>));

vi.mock('src/components/modals/RobotAPITokensTab', () => ({
  default: robotAPITokensTab,
}));

vi.mock('src/hooks/UseQuayConfig', () => ({
  useQuayConfig: () =>
    configMocks.available
      ? {
          config: {SERVER_HOSTNAME: 'quay.example.com'},
          features: {
            ROBOT_API_TOKENS: configMocks.robotAPITokensEnabled,
            SUPERUSERS_FULL_ACCESS: configMocks.superusersFullAccess,
          },
        }
      : undefined,
}));

vi.mock('src/hooks/UseOrganizations', () => ({
  useOrganizations: () => ({
    usernames: ['example'],
    isSuperUser: false,
    isLoadingSuperUserUsers: false,
  }),
}));

vi.mock('src/hooks/UseCurrentUser', () => ({
  useCurrentUser: () => ({user: userMocks.user, loading: userMocks.loading}),
}));

vi.mock('src/hooks/UseSuperuserPermissions', () => ({
  useSuperuserPermissions: () => ({canModify: userMocks.canModifyAsSuperuser}),
}));

vi.mock('src/hooks/useRobotAccounts', () => ({
  useRobotToken: () => ({regenerateRobotToken: vi.fn()}),
}));

describe('RobotTokensModal', () => {
  beforeEach(() => {
    configMocks.available = true;
    configMocks.robotAPITokensEnabled = true;
    configMocks.superusersFullAccess = true;
    userMocks.user = {username: 'example', organizations: []};
    userMocks.loading = false;
    userMocks.canModifyAsSuperuser = false;
    robotAPITokensTab.mockClear();
  });

  it('explains that static token rotation does not revoke API tokens', () => {
    render(<RobotTokensModal namespace="example" name="example+builder" />);

    expect(
      screen.getByText(/replaces only this robot's static push\/pull token/i),
    ).toBeInTheDocument();
    expect(
      screen.getByText(
        /robot API tokens remain valid and must be revoked separately/i,
      ),
    ).toBeInTheDocument();
    expect(screen.getByRole('tab', {name: /API Tokens/i})).toBeInTheDocument();
  });

  it('hides Robot API Token controls when the feature is disabled', () => {
    configMocks.robotAPITokensEnabled = false;

    render(<RobotTokensModal namespace="example" name="example+builder" />);

    expect(
      screen.queryByRole('tab', {name: /API Tokens/i}),
    ).not.toBeInTheDocument();
    expect(
      screen.queryByText(/robot API tokens remain valid/i),
    ).not.toBeInTheDocument();
  });

  it('allows an auditor to inspect a foreign robot without offering static token rotation', () => {
    userMocks.user = {
      username: 'auditor',
      global_readonly_super_user: true,
      organizations: [],
    };
    render(<RobotTokensModal namespace="otherorg" name="otherorg+builder" />);
    expect(screen.getByRole('tab', {name: 'Robot Account'})).toBeVisible();
    expect(
      screen.queryByRole('button', {name: 'Regenerate token now'}),
    ).not.toBeInTheDocument();
  });

  it('passes management permission only to a namespace manager or configured full-access superuser', () => {
    userMocks.user = {
      username: 'readonly',
      organizations: [],
      global_readonly_super_user: true,
    };
    render(<RobotTokensModal namespace="otherorg" name="otherorg+builder" />);
    expect(robotAPITokensTab).toHaveBeenLastCalledWith(
      expect.objectContaining({canManageRobotAPITokens: false}),
      expect.anything(),
    );

    userMocks.user = {
      username: 'readonly',
      organizations: [{name: 'otherorg', is_org_admin: true}],
      global_readonly_super_user: true,
    };
    configMocks.superusersFullAccess = false;
    render(<RobotTokensModal namespace="otherorg" name="otherorg+builder" />);
    expect(robotAPITokensTab).toHaveBeenLastCalledWith(
      expect.objectContaining({canManageRobotAPITokens: true}),
      expect.anything(),
    );

    userMocks.user = {username: 'example', organizations: []};
    render(<RobotTokensModal namespace="example" name="example+builder" />);
    expect(robotAPITokensTab).toHaveBeenLastCalledWith(
      expect.objectContaining({canManageRobotAPITokens: true}),
      expect.anything(),
    );

    userMocks.user = {username: 'superuser', organizations: []};
    userMocks.canModifyAsSuperuser = true;
    render(<RobotTokensModal namespace="otherorg" name="otherorg+builder" />);
    expect(robotAPITokensTab).toHaveBeenLastCalledWith(
      expect.objectContaining({canManageRobotAPITokens: false}),
      expect.anything(),
    );

    configMocks.superusersFullAccess = undefined;
    render(<RobotTokensModal namespace="otherorg" name="otherorg+builder" />);
    expect(robotAPITokensTab).toHaveBeenLastCalledWith(
      expect.objectContaining({canManageRobotAPITokens: false}),
      expect.anything(),
    );

    configMocks.available = false;
    robotAPITokensTab.mockClear();
    render(<RobotTokensModal namespace="otherorg" name="otherorg+builder" />);
    expect(robotAPITokensTab).not.toHaveBeenCalled();

    configMocks.available = true;
    configMocks.superusersFullAccess = true;
    render(<RobotTokensModal namespace="otherorg" name="otherorg+builder" />);
    expect(robotAPITokensTab).toHaveBeenLastCalledWith(
      expect.objectContaining({canManageRobotAPITokens: true}),
      expect.anything(),
    );
  });

  it('fails closed while namespace permissions are loading or unavailable', () => {
    userMocks.user = undefined;
    userMocks.loading = true;
    render(<RobotTokensModal namespace="otherorg" name="otherorg+builder" />);
    expect(robotAPITokensTab).toHaveBeenLastCalledWith(
      expect.objectContaining({canManageRobotAPITokens: false}),
      expect.anything(),
    );

    userMocks.user = {username: 'readonly'};
    userMocks.loading = false;
    render(<RobotTokensModal namespace="otherorg" name="otherorg+builder" />);
    expect(robotAPITokensTab).toHaveBeenLastCalledWith(
      expect.objectContaining({canManageRobotAPITokens: false}),
      expect.anything(),
    );
  });
});
