import {render, screen} from 'src/test-utils';
import DefaultPermissionsDropDown from './DefaultPermissionsDropDown';
import type {IDefaultPermission} from 'src/hooks/UseDefaultPermissions';

const mockUseNamespaceReadOnly = vi.hoisted(() => vi.fn(() => false));

vi.mock('src/hooks/UseNamespaceReadOnly', () => ({
  useNamespaceReadOnly: mockUseNamespaceReadOnly,
}));

vi.mock('src/hooks/UseDefaultPermissions', () => ({
  useUpdateDefaultPermission: () => ({
    setDefaultPermission: vi.fn(),
    successSetDefaultPermission: false,
    errorSetDefaultPermission: false,
  }),
}));

const defaultPermission = {
  id: 1,
  createdBy: 'testuser',
  appliedTo: 'org+robot',
  permission: 'read',
};

describe('DefaultPermissionsDropDown', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    mockUseNamespaceReadOnly.mockReturnValue(false);
  });

  it('renders dropdown toggle with permission level', () => {
    render(
      <DefaultPermissionsDropDown
        orgName="myorg"
        defaultPermission={defaultPermission as unknown as IDefaultPermission}
      />,
    );
    expect(
      screen.getByTestId(
        `${defaultPermission.createdBy}-permission-dropdown-toggle`,
      ),
    ).toBeInTheDocument();
  });

  it('dropdown toggle is enabled for non-readonly user', () => {
    render(
      <DefaultPermissionsDropDown
        orgName="myorg"
        defaultPermission={defaultPermission as unknown as IDefaultPermission}
      />,
    );
    const toggle = screen.getByTestId(
      `${defaultPermission.createdBy}-permission-dropdown-toggle`,
    );
    expect(toggle).not.toBeDisabled();
  });

  it('dropdown toggle is disabled for readonly superuser', () => {
    mockUseNamespaceReadOnly.mockReturnValue(true);
    render(
      <DefaultPermissionsDropDown
        orgName="myorg"
        defaultPermission={defaultPermission as unknown as IDefaultPermission}
      />,
    );
    const toggle = screen.getByTestId(
      `${defaultPermission.createdBy}-permission-dropdown-toggle`,
    );
    expect(toggle).toBeDisabled();
  });
});
