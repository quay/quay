import React from 'react';
import {
  Button,
  Flex,
  FlexItem,
  Icon,
  Toolbar,
  ToolbarContent,
  ToolbarItem,
} from '@patternfly/react-core';
import Conditional from 'src/components/empty/Conditional';
import {DropdownCheckbox} from 'src/components/toolbar/DropdownCheckbox';
import {SearchDropdown} from 'src/components/toolbar/SearchDropdown';
import {SearchInput} from 'src/components/toolbar/SearchInput';
import {SearchState} from 'src/components/toolbar/SearchTypes';
import {ToolbarPagination} from 'src/components/toolbar/ToolbarPagination';
import {TrashIcon} from '@patternfly/react-icons';
import type {IOAuthApplication} from 'src/resources/OAuthApplicationTypes';
import {useSuperuserPermissions} from 'src/hooks/UseSuperuserPermissions';

const OAuthApplicationsToolbar: React.FC<OAuthApplicationsToolbarProps> = (
  props,
): React.ReactElement => {
  const {isReadOnlySuperUser} = useSuperuserPermissions();

  const handleSearchChange = (searchState) => {
    props.setSearch(searchState);
    props.setPage(1);
  };

  return (
    <Toolbar>
      <ToolbarContent>
        <DropdownCheckbox
          selectedItems={props.selectedItems}
          deSelectAll={props.deSelectAll}
          allItemsList={props.allItems}
          itemsPerPageList={props.paginatedItems}
          onItemSelect={props.onItemSelect}
          id="default-perm-bulk-select"
        />
        <SearchDropdown
          items={props.searchOptions}
          searchState={props.search}
          setSearchState={handleSearchChange}
        />
        <Flex className="pf-v6-u-mr-md">
          <FlexItem>
            <SearchInput
              searchState={props.search}
              onChange={handleSearchChange}
              id="default-permissions-search"
            />
          </FlexItem>
        </Flex>
        {!isReadOnlySuperUser && (
          <Button
            onClick={props.handleCreateModalToggle}
            data-testid="create-oauth-application-button"
          >
            Create OAuth Application
          </Button>
        )}
        {!isReadOnlySuperUser && (
          <Conditional if={props.selectedItems?.length !== 0}>
            <ToolbarItem>
              <Button
                style={{paddingBottom: '0px'}}
                icon={
                  <Icon size="lg">
                    <TrashIcon />
                  </Icon>
                }
                variant="plain"
                onClick={props.handleBulkDeleteModalToggle}
                data-testid="default-perm-bulk-delete-icon"
              />
            </ToolbarItem>
          </Conditional>
        )}
        <ToolbarPagination
          itemsList={props.allItems}
          perPage={props.perPage}
          page={props.page}
          setPage={props.setPage}
          setPerPage={props.setPerPage}
        />
      </ToolbarContent>
    </Toolbar>
  );
};

interface OAuthApplicationsToolbarProps {
  selectedItems: IOAuthApplication[];
  deSelectAll: () => void;
  allItems: IOAuthApplication[];
  paginatedItems: IOAuthApplication[];
  onItemSelect: (
    item: IOAuthApplication,
    rowIndex: number,
    isSelecting: boolean,
  ) => void;
  page: number;
  setPage: (page: number) => void;
  perPage: number;
  setPerPage: (perPage: number) => void;
  searchOptions: string[];
  search: SearchState;
  setSearch: (search: SearchState) => void;
  handleCreateModalToggle: () => void;
  handleBulkDeleteModalToggle: () => void;
}

export default OAuthApplicationsToolbar;
