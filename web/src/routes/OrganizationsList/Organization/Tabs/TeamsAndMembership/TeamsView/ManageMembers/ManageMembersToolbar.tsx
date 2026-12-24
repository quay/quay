import {
  Button,
  Flex,
  FlexItem,
  PanelFooter,
  Toolbar,
  ToolbarContent,
} from '@patternfly/react-core';
import Conditional from 'src/components/empty/Conditional';
import {DropdownCheckbox} from 'src/components/toolbar/DropdownCheckbox';
import {SearchDropdown} from 'src/components/toolbar/SearchDropdown';
import {SearchInput} from 'src/components/toolbar/SearchInput';
import {SearchState} from 'src/components/toolbar/SearchTypes';
import {ToolbarPagination} from 'src/components/toolbar/ToolbarPagination';
import {ITeamMember, ITeamMembersCanSyncResponse} from 'src/hooks/UseMembers';
import {OrganizationDrawerContentType} from 'src/routes/OrganizationsList/Organization/Organization';

export default function ManageMembersToolbar(props: ManageMembersToolbarProps) {
  const handleSearchChange = (searchState) => {
    props.setSearch(searchState);
    props.setPage(1);
  };

  return (
    <>
      <Toolbar id="team-members-toolbar">
        <ToolbarContent>
          <DropdownCheckbox
            selectedItems={props.selectedTeams}
            deSelectAll={props.deSelectAll}
            allItemsList={props.allItems}
            itemsPerPageList={props.paginatedItems}
            onItemSelect={props.onItemSelect}
          />
          <SearchDropdown
            items={props.searchOptions}
            searchState={props.search}
            setSearchState={handleSearchChange}
          />
          <Flex className="pf-v6-u-mr-md">
            <FlexItem>
              <SearchInput
                id="team-member-search-input"
                searchState={props.search}
                onChange={handleSearchChange}
              />
            </FlexItem>
          </Flex>
          <Flex>
            <Conditional if={props.isAdmin && !props.isReadOnly}>
              <FlexItem>
                <Button
                  onClick={() =>
                    props.setDrawerContent(
                      OrganizationDrawerContentType.AddNewTeamMemberDrawer,
                    )
                  }
                  data-testid="add-new-member-btn"
                >
                  Add new member
                </Button>
              </FlexItem>
            </Conditional>

            <Conditional
              if={
                !props.isReadOnly &&
                props.displaySyncDirectory &&
                ['ldap', 'keystone', 'oidc'].includes(
                  props.teamCanSync?.service || '',
                )
              }
            >
              <FlexItem>
                <Button onClick={props.toggleDirectoryTeamSyncModal}>
                  Enable Team Sync
                </Button>
              </FlexItem>
            </Conditional>

            <Conditional
              if={
                !props.isReadOnly &&
                props.pageInReadOnlyMode &&
                props.teamCanSync !== null
              }
            >
              <FlexItem>
                <Button onClick={props.toggleRemoveTeamSyncModal}>
                  Remove synchronization
                </Button>
              </FlexItem>
            </Conditional>
          </Flex>
          <ToolbarPagination
            total={props.totalItems}
            perPage={props.perPage}
            page={props.page}
            setPage={props.setPage}
            setPerPage={props.setPerPage}
          />
        </ToolbarContent>
      </Toolbar>
      {props.children}
      <PanelFooter>
        <ToolbarPagination
          total={props.totalItems}
          perPage={props.perPage}
          page={props.page}
          setPage={props.setPage}
          setPerPage={props.setPerPage}
          bottom={true}
        />
      </PanelFooter>
    </>
  );
}

interface ManageMembersToolbarProps {
  selectedTeams: ITeamMember[];
  deSelectAll: () => void;
  allItems: ITeamMember[];
  paginatedItems: ITeamMember[];
  onItemSelect: (
    item: ITeamMember,
    rowIndex: number,
    isSelecting: boolean,
  ) => void;
  page: number;
  setPage: (page: number) => void;
  perPage: number;
  setPerPage: (perPage: number) => void;
  totalItems: number;
  searchOptions: string[];
  search: SearchState;
  setSearch: (search: SearchState) => void;
  children?: React.ReactNode;
  setDrawerContent: (content: OrganizationDrawerContentType) => void;
  isReadOnly: boolean;
  isAdmin: boolean;
  displaySyncDirectory: boolean;
  isDirectoryTeamSyncModalOpen: boolean;
  toggleDirectoryTeamSyncModal: () => void;
  teamCanSync?: ITeamMembersCanSyncResponse;
  pageInReadOnlyMode: boolean;
  isRemoveTeamSyncModalOpen: boolean;
  toggleRemoveTeamSyncModal: () => void;
}
