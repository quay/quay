import {test, expect} from '../../fixtures';

test.describe('OAuth consent page', {tag: ['@auth']}, () => {
  test('renders server values without Angular interpolation', async ({
    authenticatedPage: page,
    api,
  }) => {
    const applicationExpression = '{{ 7 * 7 }}';
    const applicationUri = 'https://example.com/{{ 8 * 8 }}';
    const redirectUri = 'https://example.com/oauth/callback';
    const stateExpression = '{{ 9 * 9 }}';
    const org = await api.organization('oauth-consent');
    const app = await api.oauthApplication(
      org.name,
      `consent-${applicationExpression}`,
      redirectUri,
      applicationUri,
    );
    const query = new URLSearchParams({
      response_type: 'code',
      client_id: app.clientId,
      redirect_uri: redirectUri,
      scope: 'repo:read',
      state: stateExpression,
    });

    await page.goto(`/oauth/authorize?${query.toString()}`);

    await expect(page).toHaveTitle(`Authorize ${app.name} · Quay`);
    await expect(
      page.getByRole('heading', {level: 2, name: app.name, exact: true}),
    ).toBeVisible();
    await expect(page.locator('#confirmAuthorizeModal strong')).toHaveText(
      app.name,
    );
    await expect(page.locator('input[name="state"]').first()).toHaveValue(
      stateExpression,
    );
    await expect(
      page.getByRole('heading', {level: 2}).locator('a'),
    ).toHaveCount(0);
  });
});
