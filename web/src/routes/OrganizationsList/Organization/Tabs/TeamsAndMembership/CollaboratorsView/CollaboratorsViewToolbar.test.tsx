import {render, screen} from 'src/test-utils';
import CollaboratorsViewToolbar from './CollaboratorsViewToolbar';

const mockUseNamespaceReadOnly = vi.hoisted(() => vi.fn(() => false));

vi.mock('src/hooks/UseNamespaceReadOnly', () => ({
  useNamespaceReadOnly: mockUseNamespaceReadOnly,
}));

const defaultProps = {
  orgName: 'myorg',
  selectedMembers: [],
  deSelectAll: vi.fn(),
  allItems: [],
  paginatedItems: [],
  onItemSelect: vi.fn(),
  page: 1,
  setPage: vi.fn(),
  perPage: 10,
  setPerPage: vi.fn(),
  searchOptions: ['User name'],
  search: {field: 'User name', query: ''},
  setSearch: vi.fn(),
  handleModalToggle: vi.fn(),
};

describe('CollaboratorsViewToolbar', () => {
  beforeEach(() => {
    vi.clearAllMocks();
    mockUseNamespaceReadOnly.mockReturnValue(false);
  });

  it('shows create team button for non-readonly user', () => {
    render(<CollaboratorsViewToolbar {...defaultProps} />);
    expect(screen.getByTestId('create-new-team-button')).toBeInTheDocument();
  });

  it('hides create team button for readonly superuser', () => {
    mockUseNamespaceReadOnly.mockReturnValue(true);
    render(<CollaboratorsViewToolbar {...defaultProps} />);
    expect(
      screen.queryByTestId('create-new-team-button'),
    ).not.toBeInTheDocument();
  });
});
