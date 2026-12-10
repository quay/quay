import {type Page} from '@playwright/test';
import {test, expect, getTestUsers} from '../../fixtures';

const marketplaceOrgResponse = [
  {
    id: 1,
    subscription_id: 12345678,
    user_id: 36,
    org_id: 37,
    quantity: 2,
    sku: 'MW02701',
    metadata: {
      title: 'premium',
      privateRepos: 9007199254740991,
      stripeId: 'not_a_stripe_plan',
      rh_sku: 'MW02701',
      sku_billing: true,
      plans_page_hidden: true,
    },
  },
];

const marketplaceUnlimitedResponse = [
  {
    id: 1,
    subscription_id: 12345678,
    user_id: 36,
    org_id: 37,
    quantity: 2,
    sku: 'MW02702',
    metadata: {
      title: 'premium',
      privateRepos: 9007199254740991,
      stripeId: 'not_a_stripe_plan',
      rh_sku: 'MW02702',
      sku_billing: true,
      plans_page_hidden: true,
    },
  },
];

const marketplaceUserResponse = [
  {
    id: 12345678,
    masterEndSystemName: 'Quay',
    createdEndSystemName: 'SUBSCRIPTION',
    createdDate: 1675957362000,
    lastUpdateEndSystemName: 'SUBSCRIPTION',
    lastUpdateDate: 1675957362000,
    installBaseStartDate: 1707368400000,
    installBaseEndDate: 1707368399000,
    webCustomerId: 123456,
    subscriptionNumber: '12399889',
    quantity: 2,
    effectiveStartDate: 1707368400000,
    effectiveEndDate: 3813177600,
    sku: 'MW02701',
    assigned_to_org: null,
    metadata: {
      title: 'premium',
      privateRepos: 100,
      stripeId: 'not_a_stripe_plan',
      rh_sku: 'MW02701',
      sku_billing: true,
      plans_page_hidden: true,
    },
  },
  {
    id: 11223344,
    masterEndSystemName: 'Quay',
    createdEndSystemName: 'SUBSCRIPTION',
    createdDate: 1675957362000,
    lastUpdateEndSystemName: 'SUBSCRIPTION',
    lastUpdateDate: 1675957362000,
    installBaseStartDate: 1707368400000,
    installBaseEndDate: 1707368399000,
    webCustomerId: 123456,
    subscriptionNumber: '12399889',
    quantity: 1,
    effectiveStartDate: 1707368400000,
    effectiveEndDate: 3813177600,
    sku: 'MW02701',
    assigned_to_org: null,
    metadata: {
      title: 'premium',
      privateRepos: 100,
      stripeId: 'not_a_stripe_plan',
      rh_sku: 'MW02701',
      sku_billing: true,
      plans_page_hidden: true,
    },
  },
];

const plansResponse = {
  hasSubscription: false,
  isExistingCustomer: true,
  plan: 'free',
  usedPrivateRepos: 0,
};

const privateResponse = {
  privateAllowed: true,
  privateCount: 0,
};

// Plan information derives private repository capacity from the plan catalog.
// The app requests /api/v1/plans/ (trailing slash) and reads `plans` from it.
const plansCatalogResponse = {
  plans: [
    {
      stripeId: 'free',
      title: 'Free',
      price: 0,
      privateRepos: 0,
      audience: 'Free for open source',
      deprecated: false,
      bus_features: false,
      free_trial_days: 0,
      superseded_by: null,
      plans_page_hidden: false,
    },
  ],
};

async function enableMarketplace(page: Page): Promise<void> {
  await page.route('**/config', async (route) => {
    const response = await route.fetch();
    const body = await response.json();
    body.features.BILLING = true;
    body.features.RH_MARKETPLACE = true;
    await route.fulfill({response, body: JSON.stringify(body)});
  });
}

async function mockCommonEndpoints(page: Page): Promise<void> {
  await page.route('**/api/v1/user/marketplace', async (route) => {
    await route.fulfill({json: marketplaceUserResponse});
  });
  await page.route('**/api/v1/user/private', async (route) => {
    await route.fulfill({json: privateResponse});
  });
  await page.route('**/api/v1/user/plan', async (route) => {
    await route.fulfill({json: plansResponse});
  });
}

test.describe('Marketplace Subscriptions', {tag: ['@marketplace']}, () => {
  test(
    'renders billing information when marketplace is disabled',
    {tag: ['@PROJQUAY-12348']},
    async ({authenticatedPage, api, quayConfig}) => {
      test.skip(
        quayConfig?.features?.BILLING !== true ||
          quayConfig?.features?.RH_MARKETPLACE !== false,
        'Requires Billing enabled and RH Marketplace disabled',
      );
      const org = await api.organization('mktdisabled');
      const pageErrors: Error[] = [];
      const marketplaceRequests: string[] = [];

      authenticatedPage.on('pageerror', (error) => pageErrors.push(error));
      authenticatedPage.on('request', (request) => {
        if (request.url().includes('/marketplace')) {
          marketplaceRequests.push(request.url());
        }
      });

      await authenticatedPage.goto(`/organization/${org.name}?tab=Settings`);
      await authenticatedPage.getByText('Plan information').click();

      // The invoice email field lives in the Invoice settings modal.
      await authenticatedPage.getByTestId('invoice-settings-button').click();
      await expect(
        authenticatedPage.getByTestId('billing-invoice-email'),
      ).toBeVisible();
      expect(marketplaceRequests).toEqual([]);
      expect(pageErrors).toEqual([]);
    },
  );

  test('lists user marketplace subscriptions', async ({
    authenticatedPage,
    quayConfig,
  }) => {
    const username = getTestUsers(quayConfig).user.username;

    await enableMarketplace(authenticatedPage);
    await mockCommonEndpoints(authenticatedPage);

    await authenticatedPage.goto(`/organization/${username}/subscriptions`);

    // One row per subscription, keyed by subscription id.
    const first = authenticatedPage.getByTestId('subscription-row-12345678');
    await expect(first).toBeVisible();
    await expect(first).toContainText('MW02701');
    await expect(first).toContainText('2');
    const second = authenticatedPage.getByTestId('subscription-row-11223344');
    await expect(second).toBeVisible();
    await expect(second).toContainText('MW02701');
    await expect(second).toContainText('1');
  });

  test('attaches and removes org marketplace subscriptions', async ({
    authenticatedPage,
    api,
  }) => {
    const org = await api.organization('mktplace');

    await enableMarketplace(authenticatedPage);
    await mockCommonEndpoints(authenticatedPage);
    await authenticatedPage.route('**/api/v1/plans/', async (route) => {
      await route.fulfill({json: plansCatalogResponse});
    });
    await authenticatedPage.route(
      `**/api/v1/organization/${org.name}/plan`,
      async (route) => {
        await route.fulfill({json: plansResponse});
      },
    );
    await authenticatedPage.route(
      `**/api/v1/organization/${org.name}/marketplace/batchremove`,
      async (route) => {
        await route.fulfill({status: 200, body: 'Okay'});
      },
    );
    await authenticatedPage.route(
      `**/api/v1/organization/${org.name}/marketplace`,
      async (route) => {
        if (route.request().method() === 'POST') {
          await route.fulfill({status: 200, body: 'Okay'});
        } else {
          await route.fulfill({json: marketplaceOrgResponse});
        }
      },
    );

    await authenticatedPage.goto(`/organization/${org.name}?tab=Settings`);
    await authenticatedPage.getByText('Plan information').click();

    // Plan information only summarizes subscriptions; attach and remove live on
    // the Subscriptions page it links to.
    await authenticatedPage
      .getByRole('link', {name: 'View subscriptions'})
      .click();
    await expect(
      authenticatedPage.getByTestId('subscription-list'),
    ).toBeVisible();

    // Attach subscription
    await authenticatedPage
      .getByRole('button', {name: 'Attach subscriptions'})
      .click();
    await authenticatedPage.getByTestId('subscription-select-toggle').click();
    await authenticatedPage.getByRole('option', {name: /2x MW02701/}).click();
    const attachResponse = authenticatedPage.waitForResponse(
      (resp) =>
        resp.url().includes(`/organization/${org.name}/marketplace`) &&
        resp.request().method() === 'POST' &&
        !resp.url().includes('batchremove'),
    );
    await authenticatedPage.getByRole('button', {name: 'Confirm'}).click();
    const attachResp = await attachResponse;
    expect(attachResp.status()).toBe(200);
    await expect(
      authenticatedPage.getByText('Successfully attached subscription'),
    ).toBeVisible();
    await expect(authenticatedPage.getByRole('dialog')).toBeHidden();

    // Remove subscription
    await authenticatedPage
      .getByRole('button', {name: 'Remove subscriptions'})
      .click();
    await authenticatedPage.getByTestId('subscription-select-toggle').click();
    await authenticatedPage.getByRole('option', {name: /2x MW02701/}).click();
    const removeResponse = authenticatedPage.waitForResponse(
      (resp) =>
        resp.url().includes(`/marketplace/batchremove`) &&
        resp.request().method() === 'POST',
    );
    await authenticatedPage.getByRole('button', {name: 'Confirm'}).click();
    const removeResp = await removeResponse;
    expect(removeResp.status()).toBe(200);
    await expect(
      authenticatedPage.getByText('Successfully removed subscription'),
    ).toBeVisible();
  });

  test('shows unlimited private repos for unlimited subscription SKU', async ({
    authenticatedPage,
    api,
  }) => {
    const org = await api.organization('mktunlim');

    await enableMarketplace(authenticatedPage);
    await mockCommonEndpoints(authenticatedPage);
    await authenticatedPage.route('**/api/v1/plans/', async (route) => {
      await route.fulfill({json: plansCatalogResponse});
    });
    await authenticatedPage.route(
      `**/api/v1/organization/${org.name}/private`,
      async (route) => {
        await route.fulfill({json: privateResponse});
      },
    );
    await authenticatedPage.route(
      `**/api/v1/organization/${org.name}/plan`,
      async (route) => {
        await route.fulfill({json: plansResponse});
      },
    );
    await authenticatedPage.route(
      `**/api/v1/organization/${org.name}/marketplace`,
      async (route) => {
        await route.fulfill({json: marketplaceUnlimitedResponse});
      },
    );

    await authenticatedPage.goto(`/organization/${org.name}?tab=Settings`);
    await authenticatedPage.getByText('Plan information').click();

    await expect(
      authenticatedPage
        .getByTestId('plan-information')
        .getByText('0 of unlimited private repositories used'),
    ).toBeVisible();
  });
});
