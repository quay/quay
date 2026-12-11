import {useState} from 'react';
import {render, screen, userEvent, within} from 'src/test-utils';
import TeamView from './TeamView';

type Team = {
  name: string;
  role: string;
  member_count: number;
  last_updated: string | null;
};

// 25 teams: with the default page size of 20, team21..team25 are on page 2.
const teams: Team[] = Array.from({length: 25}, (_, index) => ({
  name: `team${String(index + 1).padStart(2, '0')}`,
  role: 'member',
  member_count: 1,
  last_updated: null,
}));

function Harness({initiallySelected = []}: {initiallySelected?: Team[]}) {
  const [selectedTeams, setSelectedTeams] = useState<Team[]>(initiallySelected);
  return (
    <TeamView
      items={teams}
      selectedTeams={selectedTeams}
      setSelectedTeams={setSelectedTeams}
      showCheckbox
      showToggleGroup
      filterWithDropdown={false}
    />
  );
}

const rowCheckbox = (name: string) =>
  within(screen.getByTestId(`checkbox-row-${name}`)).getByRole('checkbox');

describe('TeamView', () => {
  it('goes back to the first page when switching to the Selected view', async () => {
    // Regression: the page was never reset on a mode change, so switching to
    // "Selected" (fewer items) from page 2 landed on a blank table.
    render(<Harness initiallySelected={[teams[0]]} />);

    await userEvent.click(
      screen.getAllByRole('button', {name: 'Go to next page'})[0],
    );
    expect(screen.getByText('team21')).toBeInTheDocument();
    expect(screen.queryByText('team01')).not.toBeInTheDocument();

    await userEvent.click(screen.getByRole('button', {name: 'Selected'}));

    expect(screen.getByText('team01')).toBeInTheDocument();
    expect(screen.queryByText('team21')).not.toBeInTheDocument();
  });

  it('lists only the selected teams in the Selected view and follows the selection', async () => {
    render(<Harness />);

    await userEvent.click(rowCheckbox('team03'));
    await userEvent.click(screen.getByRole('button', {name: 'Selected'}));

    expect(screen.getByText('team03')).toBeInTheDocument();
    expect(screen.queryByText('team04')).not.toBeInTheDocument();

    // Deselecting while in the Selected view removes the row.
    await userEvent.click(rowCheckbox('team03'));
    expect(screen.queryByText('team03')).not.toBeInTheDocument();
  });

  it('shows every team again when switching back to All', async () => {
    render(<Harness initiallySelected={[teams[2]]} />);

    await userEvent.click(screen.getByRole('button', {name: 'Selected'}));
    expect(screen.queryByText('team04')).not.toBeInTheDocument();

    await userEvent.click(screen.getByRole('button', {name: 'All'}));
    expect(screen.getByText('team04')).toBeInTheDocument();
    expect(screen.getByText('team20')).toBeInTheDocument();
    // Page size is 20, so the 21st team is on the next page.
    expect(screen.queryByText('team21')).not.toBeInTheDocument();
  });
});
