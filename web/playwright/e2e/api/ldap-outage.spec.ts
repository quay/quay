/*
Verifies that Quay continues to serve robots while LDAP is down (PROJQUAY-15134).

Stops the LDAP container, so it skips itself unless PLAYWRIGHT_LDAP_OUTAGE_E2E=1 and
must run with no other tests.
*/
import {execFileSync} from 'node:child_process';
import {test, expect} from '../../fixtures';
import {TEST_USERS_LDAP} from '../../global-setup';
import {ApiClient} from '../../utils/api';
import {getV2Token} from '../../utils/api/auth';
import {API_URL} from '../../utils/config';
import {pullImage, pushImage} from '../../utils/container';

const outageE2E = process.env.PLAYWRIGHT_LDAP_OUTAGE_E2E === '1';
const runtime = process.env.CONTAINER_RUNTIME || 'docker';

function ldapContainer(action: 'start' | 'stop') {
  execFileSync(runtime, [action, 'quay-ldap']);
}

test.describe(
  'LDAP outage',
  {tag: ['@api', '@auth', '@ldap-outage', '@PROJQUAY-15134']},
  () => {
    test.skip(!outageE2E, 'required PLAYWRIGHT_LDAP_OUTAGE_E2E=1');

    // runs even if the test fails or times out.
    test.afterEach(() => ldapContainer('start'));

    test('robots and existing sessions keep working', async ({
      api,
      playwright,
      request,
    }) => {
      test.setTimeout(180_000);

      const org = await api.organization('outage');
      const repo = await api.repository(org.name);
      const robot = await api.robot(org.name);
      await api.repositoryPermission(
        org.name,
        repo.name,
        'user',
        robot.fullName,
        'write',
      );

      const {admin, user} = TEST_USERS_LDAP;
      const adminContext = await playwright.request.newContext({
        ignoreHTTPSErrors: true,
      });
      await new ApiClient(adminContext).signIn(admin.username, admin.password);

      const visitorContext = await playwright.request.newContext({
        ignoreHTTPSErrors: true,
      });

      const visitor = new ApiClient(visitorContext);

      const authHealthy = async () => {
        const response = await request.get(`${API_URL}/health/instance`);
        return (await response.json()).data.services.auth;
      };

      // stop the LDAP container
      ldapContainer('stop');

      await test.step('health reports LDAP down but stays 200', async () => {
        await expect.poll(authHealthy, {timeout: 30_000}).toBe(false);
        const response = await request.get(`${API_URL}/health/instance`);
        expect(response.status()).toBe(200);
      });

      await test.step('a robot can still push', async () => {
        await pushImage(
          org.name,
          repo.name,
          'outage',
          robot.fullName,
          robot.token,
        );

        const token = await getV2Token(
          request,
          API_URL,
          robot.fullName,
          robot.token,
          `repository:${repo.fullName}:pull`,
        );

        const headers = {
          Authorization: `Bearer ${token}`,
          Accept: [
            'application/vnd.oci.image.manfest.v1+json',
            'application/vnd.docker.distribution.manifest.v2+json',
          ].join(', '),
        };

        const tags = await request.get(
          `${API_URL}/v2/${repo.fullName}/tags/list`,
          {headers},
        );
        expect((await tags.json()).tags).toContain('outage');

        const manifest = await request.get(
          `${API_URL}/v2/${repo.fullName}/manifests/outage`,
          {headers},
        );
        expect(manifest.status()).toBe(200);

        // download the layers, not just the manifest
        await pullImage(
          org.name,
          repo.name,
          'outage',
          robot.fullName,
          robot.token,
        );
      });

      await test.step('a configured superuser keeps access', async () => {
        const response = await adminContext.get(`${API_URL}/api/v1/user/`);
        expect((await response.json()).super_user).toBe(true);
      });

      await test.step('a new password login fails clearly', async () => {
        await expect(
          visitor.signIn(user.username, user.password),
        ).rejects.toThrow(/LDAP server is unavailable/);
      });

      await test.step('logins work again after recovery', async () => {
        ldapContainer('start');
        await expect.poll(authHealthy, {timeout: 60_000}).toBe(true);
        await expect(async () => {
          await visitor.signIn(user.username, user.password);
        }).toPass({timeout: 60_000});
      });

      await adminContext.dispose();
      await visitorContext.dispose();
    });
  },
);
