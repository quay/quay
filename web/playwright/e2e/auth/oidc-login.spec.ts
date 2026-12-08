import {test, expect, uniqueName} from '../../fixtures';
import {TEST_USERS_OIDC} from '../../global-setup';
import {API_URL, BASE_URL} from '../../utils/config';

test.describe(
  'OIDC Login via Keycloak',
  {tag: ['@auth', '@auth:OIDC', '@critical']},
  () => {
    test('logs in via Keycloak OIDC provider', async ({
      browser,
      quayConfig,
    }) => {
      const provider = quayConfig.external_login?.[0];
      if (!provider) throw new Error('No external login provider configured');

      // Give this login a unique marker so parallel tests and earlier logins
      // cannot satisfy the audit assertion.
      const userAgent = `quay-oidc-audit/${uniqueName('login')}`;
      const context = await browser.newContext({userAgent});
      try {
        const page = await context.newPage();

        await page.goto('/signin');

        // A single provider redirects automatically when direct login is disabled.
        if (
          quayConfig.external_login?.length !== 1 ||
          quayConfig.features?.DIRECT_LOGIN
        ) {
          await page.getByTestId(`external-login-${provider.id}`).click();
        }

        // Should be redirected to Keycloak login page
        await page.waitForURL(/.*realms\/quay.*/, {timeout: 15000});

        // Fill in Keycloak credentials
        await page.fill('#username', TEST_USERS_OIDC.user.username);
        await page.fill('#password', TEST_USERS_OIDC.user.password);
        await page.click('#kc-login');

        // Should be redirected back to Quay and logged in
        await page.waitForURL(
          (url) =>
            url.origin === new URL(BASE_URL).origin &&
            !url.pathname.startsWith('/oauth') &&
            url.pathname !== '/signin',
          {
            timeout: 15000,
          },
        );

        // Verify we're logged in and not on an error route
        await expect(page).not.toHaveURL(/\/signin/);
        await expect(page).not.toHaveURL(/\/oauth-error/);

        const userResponse = await context.request.get(
          `${API_URL}/api/v1/user/`,
        );
        expect(userResponse.ok()).toBeTruthy();
        expect((await userResponse.json()).username).toBe(
          TEST_USERS_OIDC.user.username,
        );

        // User logs are scoped to the signed-in account and do not depend on
        // FEATURE_USER_LOG_ACCESS, which controls the legacy UI tab.
        await expect
          .poll(
            async () => {
              const matches: Array<{performer?: {name: string}}> = [];
              const seenPages = new Set<string>();
              let pagesFetched = 0;
              let nextPage: string | undefined;
              do {
                // Encrypted cursors can differ even when their position repeats.
                if (pagesFetched++ >= 50) {
                  throw new Error('Usage log pagination exceeded 50 pages');
                }
                const response = await context.request.get(
                  `${API_URL}/api/v1/user/logs`,
                  {
                    params: nextPage ? {next_page: nextPage} : {},
                  },
                );
                expect(response.ok()).toBeTruthy();
                const result = (await response.json()) as {
                  logs: Array<{
                    kind: string;
                    metadata: {type?: string; useragent?: string};
                    performer?: {name: string};
                  }>;
                  next_page?: string;
                  search_unavailable?: boolean;
                };
                expect(result.search_unavailable).not.toBe(true);
                matches.push(
                  ...result.logs.filter(
                    (entry) =>
                      entry.kind === 'login_success' &&
                      entry.metadata.type === 'quayauth' &&
                      entry.metadata.useragent === userAgent,
                  ),
                );
                nextPage = result.next_page;
                if (nextPage) {
                  if (seenPages.has(nextPage)) {
                    throw new Error(
                      'Usage log pagination returned a repeated cursor',
                    );
                  }
                  seenPages.add(nextPage);
                }
              } while (nextPage);
              return matches;
            },
            {timeout: 15_000},
          )
          .toEqual([
            expect.objectContaining({
              performer: expect.objectContaining({
                name: TEST_USERS_OIDC.user.username,
              }),
            }),
          ]);
      } finally {
        await context.close();
      }
    });

    test('first-time OIDC user creates Quay account', async ({
      browser,
      quayConfig,
    }) => {
      test.skip(
        !quayConfig?.external_login?.length,
        'No external login providers configured',
      );

      const context = await browser.newContext();
      const page = await context.newPage();

      await page.goto('/signin');

      const provider = quayConfig.external_login?.[0];
      if (!provider) return;
      await page.getByTestId(`external-login-${provider.id}`).click();

      // Login with a user that hasn't logged into Quay before
      await page.waitForURL(/.*realms\/quay.*/, {timeout: 15000});
      await page.fill('#username', 'readonly_oidc');
      await page.fill('#password', 'password');
      await page.click('#kc-login');

      // Should be redirected back to Quay (may go to updateuser for first-time setup)
      await page.waitForURL(
        /.*localhost.*(organization|updateuser|repository|oauth2).*/,
        {timeout: 15000},
      );

      // Verify not on error or signin routes
      await expect(page).not.toHaveURL(/\/signin/);
      await expect(page).not.toHaveURL(/\/oauth-error/);

      await page.close();
      await context.close();
    });
  },
);
