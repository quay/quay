/**
 * V2 Auth robot JWT credential tests.
 *
 * Regression test for QUAYIO-2523: a robot authenticating to /v2/auth with a
 * JWT password that fails verification must get 401, not 500.
 *
 * Producing a genuinely expired registry JWT requires the instance's signing
 * key, which the e2e suite cannot access. Instead this test takes a real
 * Quay-signed registry JWT and rewrites its expiry, so signature validation
 * fails with the same InvalidBearerTokenException an expired token raises.
 */

import {test, expect} from '../../fixtures';
import {getV2Token} from '../../utils/api/auth';
import {API_URL} from '../../utils/config';

function expireJwt(token: string): string {
  const [header, payload, signature] = token.split('.');
  const claims = JSON.parse(
    Buffer.from(payload, 'base64url').toString('utf-8'),
  );
  claims.exp = Math.floor(Date.now() / 1000) - 3600;
  const expiredPayload = Buffer.from(JSON.stringify(claims)).toString(
    'base64url',
  );
  return `${header}.${expiredPayload}.${signature}`;
}

test.describe(
  'V2 Auth robot JWT credentials',
  {tag: ['@api', '@auth', '@QUAYIO-2523']},
  () => {
    test('robot with an unverifiable JWT password gets 401 instead of 500', async ({
      api,
      request,
    }) => {
      const org = await api.organization('jwtbot');
      const robot = await api.robot(org.name, 'expired');

      // Obtain a genuine Quay-signed registry JWT for this robot, then make it
      // look expired. The signature no longer matches, so decoding fails the
      // same way it does for an actually expired token.
      const validToken = await getV2Token(
        request,
        API_URL,
        robot.fullName,
        robot.token,
      );
      const expiredToken = expireJwt(validToken);

      const params = new URLSearchParams({
        service: new URL(API_URL).host,
        scope: `repository:${org.name}/nonexistent:pull`,
      });
      const response = await request.get(
        `${API_URL}/v2/auth?${params.toString()}`,
        {
          headers: {
            Authorization: `Basic ${Buffer.from(
              `${robot.fullName}:${expiredToken}`,
            ).toString('base64')}`,
          },
        },
      );

      expect(response.status()).toBe(401);
      const body = await response.json();
      expect(body.errors[0].code).toBe('UNAUTHORIZED');
    });
  },
);
