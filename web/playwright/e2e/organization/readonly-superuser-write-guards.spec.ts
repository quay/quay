import type {Page} from '@playwright/test';
import {test, expect} from '../../fixtures';

async function checkCreateButtons(page: Page, org: string, canCreate: boolean) {
  await page.goto(`/organization/${org}?tab=OAuthApplications`);
  await expect(
    page.getByText("doesn't have any OAuth applications"),
  ).toBeVisible();
  const createApplication = page.getByTestId('create-oauth-application-button');
  if (canCreate) await expect(createApplication).toBeEnabled();
  else await expect(createApplication).toHaveCount(0);

  await page.getByRole('tab', {name: 'Teams and membership'}).click();
  await expect(
    page.getByRole('columnheader', {name: 'Team Name'}),
  ).toBeVisible();
  const createTeam = page.getByTestId('create-new-team-button');
  if (canCreate) await expect(createTeam).toBeEnabled();
  else await expect(createTeam).toHaveCount(0);

  await page.getByRole('tab', {name: 'Default permissions'}).click();
  await expect(page.getByTestId('default-permissions-table')).toBeVisible();
  const createPermission = page.getByTestId('create-default-permissions-btn');
  if (canCreate) await expect(createPermission).toBeEnabled();
  else await expect(createPermission).toHaveCount(0);
}

test.describe(
  'Organization write actions',
  {tag: ['@organization', '@PROJQUAY-12394']},
  () => {
    test('an organization admin can create resources', async ({
      authenticatedPage,
      api,
    }) => {
      const org = await api.organization('orgadmin');
      await checkCreateButtons(authenticatedPage, org.name, true);
    });

    test('a global readonly viewer can inspect another organization without write actions', async ({
      readonlyPage,
      readonlyApi,
      api,
    }) => {
      const viewer = await readonlyApi.raw.getCurrentUser();
      expect(viewer.global_readonly_super_user).toBe(true);
      const org = await api.organization('orgviewer');
      await checkCreateButtons(readonlyPage, org.name, false);

      const app = await api.oauthApplication(org.name, 'existing');
      await readonlyPage.goto(
        `/organization/${org.name}?tab=OAuthApplications`,
      );
      await expect(
        readonlyPage
          .getByTestId('oauth-applications-table')
          .getByRole('button', {name: app.name}),
      ).toBeVisible();
      await expect(
        readonlyPage.getByTestId('create-oauth-application-button'),
      ).toHaveCount(0);
    });

    test('a read-only viewer can inspect robot and team details without editing them', async ({
      readonlyPage: page,
      readonlyApi,
      api,
    }) => {
      expect(
        (await readonlyApi.raw.getCurrentUser()).global_readonly_super_user,
      ).toBe(true);
      const org = await api.organization('inspect');
      const robot = await api.robot(org.name);
      const team = await api.team(org.name);
      const repo = await api.repository(org.name);
      await api.repositoryPermission(
        org.name,
        repo.name,
        'user',
        robot.fullName,
        'read',
      );
      await api.repositoryPermission(
        org.name,
        repo.name,
        'team',
        team.name,
        'write',
      );

      await page.goto(`/organization/${org.name}?tab=Robotaccounts`);
      const row = page.getByRole('row').filter({hasText: robot.fullName});
      await expect(row.getByRole('checkbox')).toBeDisabled();
      await expect(
        page.getByRole('button', {name: 'Delete selected items'}),
      ).toHaveCount(0);
      await row.getByRole('link', {name: robot.fullName}).click();
      const dialog = page.getByRole('dialog');
      await expect(
        dialog.getByRole('tab', {name: 'Robot Account'}),
      ).toBeVisible();
      await expect(
        dialog.getByRole('button', {name: 'Regenerate token now'}),
      ).toHaveCount(0);
      await dialog
        .getByRole('button', {name: 'Close', exact: true})
        .last()
        .click();

      await row.getByRole('link', {name: /repositor/i}).click();
      const repoRow = dialog
        .getByRole('row')
        .filter({has: page.getByText(repo.name, {exact: true})});
      await expect(repoRow.getByText(/^read$/i)).toBeVisible();
      await expect(dialog.getByRole('button', {name: 'Save'})).toHaveCount(0);
      await expect(
        dialog.getByRole('button', {name: 'Toggle bulk permissions'}),
      ).toHaveCount(0);
      await dialog
        .getByRole('button', {name: 'Close', exact: true})
        .last()
        .click();

      await page.getByRole('tab', {name: 'Teams and membership'}).click();
      const teamRow = page
        .getByRole('row')
        .filter({has: page.getByRole('link', {name: team.name, exact: true})});
      await teamRow
        .locator('td[data-label="Repositories"]')
        .getByRole('link')
        .click();
      await expect(repoRow.getByText(/^write$/i)).toBeVisible();
      await expect(dialog.getByRole('button', {name: 'Update'})).toHaveCount(0);
      await expect(
        dialog.getByTestId(`${repo.name}-role-dropdown-toggle`),
      ).toHaveCount(0);
    });

    test('a global readonly viewer with explicit org admin membership can create resources', async ({
      readonlyPage,
      readonlyApi,
      api,
    }) => {
      const viewer = await readonlyApi.raw.getCurrentUser();
      expect(viewer.global_readonly_super_user).toBe(true);
      const org = await api.organization('orggrant');
      const team = await api.team(org.name, 'local-admins', 'admin');
      await api.teamMember(org.name, team.name, viewer.username);
      await readonlyApi.acceptTeamInviteForOrganization(org.name);
      const member = await readonlyApi.raw.getCurrentUser();
      expect(member.organizations).toContainEqual(
        expect.objectContaining({name: org.name, is_org_admin: true}),
      );
      await checkCreateButtons(readonlyPage, org.name, true);
      await readonlyPage.getByRole('tab', {name: 'OAuth Applications'}).click();
      await readonlyPage.getByTestId('create-oauth-application-button').click();
      await readonlyPage
        .getByTestId('application-name-input')
        .fill('locally-managed');
      await readonlyPage.getByTestId('create-oauth-submit').click();
      await expect(
        readonlyPage
          .getByTestId('oauth-applications-table')
          .getByRole('button', {name: 'locally-managed', exact: true}),
      ).toBeVisible();
    });
  },
);
