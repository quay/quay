/**
 * V2 Registry API tests.
 *
 * Ported from Cypress: quay_api_v2_testing.cy.js
 *
 * Covers the Docker V2 registry endpoints:
 *   - Tag listing
 *   - Manifest retrieval (by tag and digest)
 *   - Referrers listing (OCI 1.1)
 *   - Catalog listing
 *   - Manifest deletion (by digest and tag)
 *
 * All tests use a raw Playwright request context (no CSRF) and
 * authenticate via V2 bearer tokens.
 */

import {createHash} from 'crypto';
import path from 'path';
import {test, expect, uniqueName, getTestUsers} from '../../fixtures';
import {ApiClient} from '../../utils/api';
import {getV2Token} from '../../utils/api/auth';
import {pushImage, orasAttach, isOrasAvailable} from '../../utils/container';
import {API_URL} from '../../utils/config';
import type {APIRequestContext} from '@playwright/test';

const DOCKER_MANIFEST_V2 =
  'application/vnd.docker.distribution.manifest.v2+json';

// Accept both Docker and OCI manifest types. pushImage() copies the image with
// skopeo's default format, which is OCI when the upstream image
// (quay.io/prometheus/busybox:latest) is published as an OCI index. With a
// Docker-only Accept, Quay falls back to a synthetic schema1 manifest that has
// no layers/config, breaking the tag-fetch tests below.
const ACCEPT_MANIFESTS = [
  DOCKER_MANIFEST_V2,
  'application/vnd.docker.distribution.manifest.list.v2+json',
  'application/vnd.oci.image.manifest.v1+json',
  'application/vnd.oci.image.index.v1+json',
].join(', ');

test.describe('V2 Registry API', {tag: ['@api', '@v2', '@container']}, () => {
  // Tests share state (orgName, repoName, manifestDigest) and must run
  // sequentially — e.g. "delete manifest by digest" invalidates the digest
  // for later tests.
  test.describe.configure({mode: 'serial'});

  let username: string;
  let password: string;

  // Shared state across serial tests
  let orgName: string;
  let repoName: string;
  let manifestDigest: string;

  test.beforeAll(({cachedQuayConfig}) => {
    ({username, password} = getTestUsers(cachedQuayConfig).user);
  });

  test.beforeAll(async ({userContext, cachedContainerAvailable}) => {
    // Skip setup if registry image tooling is unavailable (tests auto-skip via @container tag)
    if (!cachedContainerAvailable) return;

    const api = new ApiClient(userContext.request);

    orgName = uniqueName('v2org');
    repoName = uniqueName('v2repo');

    // Create organization
    await api.createOrganization(orgName, `${orgName}@example.com`);

    // Create repository
    await api.createRepository(orgName, repoName, 'public');

    // Push a test image so tags/manifests exist
    await pushImage(orgName, repoName, 'latest', username, password);

    // Fetch the manifest digest up-front so all tests can use it
    const scope = `repository:${orgName}/${repoName}:pull,push`;
    const v2Token = await getV2Token(
      userContext.request,
      API_URL,
      username,
      password,
      scope,
    );
    const r = await userContext.request.get(
      `${API_URL}/v2/${orgName}/${repoName}/manifests/latest`,
      {
        headers: {
          authorization: `Bearer ${v2Token}`,
          Accept: ACCEPT_MANIFESTS,
        },
      },
    );
    expect(r.status()).toBe(200);
    manifestDigest = r.headers()['docker-content-digest'];
    expect(manifestDigest).toBeTruthy();
  });

  test.afterAll(async ({userContext, cachedContainerAvailable}) => {
    if (!cachedContainerAvailable || !orgName) return;

    const api = new ApiClient(userContext.request);
    try {
      await api.deleteRepository(orgName, repoName);
    } catch {
      /* ignore cleanup errors */
    }
    try {
      await api.deleteOrganization(orgName);
    } catch {
      /* ignore cleanup errors */
    }
  });

  test(
    'list tags of image repository',
    {tag: '@ldap-smoke'},
    async ({request}) => {
      const scope = `repository:${orgName}/${repoName}:pull,push`;
      const v2Token = await getV2Token(
        request,
        API_URL,
        username,
        password,
        scope,
      );

      const r = await request.get(
        `${API_URL}/v2/${orgName}/${repoName}/tags/list`,
        {headers: {authorization: `Bearer ${v2Token}`}},
      );
      expect(r.status()).toBe(200);

      const body = await r.json();
      expect(body.tags).toContain('latest');
    },
  );

  test('get manifest by tag name', async ({request}) => {
    const scope = `repository:${orgName}/${repoName}:pull,push`;
    const v2Token = await getV2Token(
      request,
      API_URL,
      username,
      password,
      scope,
    );

    const r = await request.get(
      `${API_URL}/v2/${orgName}/${repoName}/manifests/latest`,
      {
        headers: {
          authorization: `Bearer ${v2Token}`,
          Accept: ACCEPT_MANIFESTS,
        },
      },
    );
    expect(r.status()).toBe(200);

    const body = await r.json();
    expect(body.layers).toBeTruthy();

    const digest = r.headers()['docker-content-digest'];
    expect(digest).toBeTruthy();
  });

  test('get manifest by digest', async ({request}) => {
    expect(manifestDigest).toBeTruthy();

    const scope = `repository:${orgName}/${repoName}:pull,push`;
    const v2Token = await getV2Token(
      request,
      API_URL,
      username,
      password,
      scope,
    );

    const r = await request.get(
      `${API_URL}/v2/${orgName}/${repoName}/manifests/${manifestDigest}`,
      {
        headers: {
          authorization: `Bearer ${v2Token}`,
          Accept: DOCKER_MANIFEST_V2,
        },
      },
    );
    expect(r.status()).toBe(200);

    const body = await r.json();
    expect(body.layers).toBeTruthy();
  });

  test('list referrers for manifest', async ({request}) => {
    const orasAvailable = await isOrasAvailable();
    test.skip(!orasAvailable, 'oras CLI required for referrer tests');

    expect(manifestDigest).toBeTruthy();

    const fixturesDir = path.resolve(__dirname, '../../fixtures/oras');

    // Attach three different artifact types
    orasAttach(
      orgName,
      repoName,
      'latest',
      username,
      password,
      'application/spdx+json',
      'producer=syft 0.63.0',
      path.join(fixturesDir, 'referrer.spdx.json'),
    );

    orasAttach(
      orgName,
      repoName,
      'latest',
      username,
      password,
      'text/spdx',
      'producer=syft 0.63.0',
      path.join(fixturesDir, 'referrer.spdx.md'),
    );

    orasAttach(
      orgName,
      repoName,
      'latest',
      username,
      password,
      'application/vnd.cyclonedx+json',
      'producer=syft 0.63.0',
      path.join(fixturesDir, 'referrer.cyclonedx.json'),
    );

    const scope = `repository:${orgName}/${repoName}:pull,push`;
    const v2Token = await getV2Token(
      request,
      API_URL,
      username,
      password,
      scope,
    );

    // Referrer index may take a moment to reflect all three attachments;
    // poll until the count stabilises instead of asserting immediately.
    await expect
      .poll(
        async () => {
          const r = await request.get(
            `${API_URL}/v2/${orgName}/${repoName}/referrers/${manifestDigest}`,
            {headers: {authorization: `Bearer ${v2Token}`}},
          );
          expect(r.status()).toBe(200);
          const body = await r.json();
          return body.manifests.length;
        },
        {
          message: 'Waiting for referrer index to contain all 3 attachments',
          timeout: 10_000,
          intervals: [500, 1_000, 2_000],
        },
      )
      .toBe(3);

    // Filtered referrer queries must return only the requested artifact
    // type and use a cache entry distinct from the unfiltered result.
    const filtered = await request.get(
      `${API_URL}/v2/${orgName}/${repoName}/referrers/${manifestDigest}?artifactType=${encodeURIComponent(
        'application/spdx+json',
      )}`,
      {headers: {authorization: `Bearer ${v2Token}`}},
    );
    expect(filtered.status()).toBe(200);
    const filteredBody = await filtered.json();
    expect(filteredBody.manifests).toHaveLength(1);
    expect(filteredBody.manifests[0].artifactType).toBe(
      'application/spdx+json',
    );
  });

  test('get catalog', async ({request}) => {
    const scope = `repository:${orgName}/${repoName}:pull,push`;
    const v2Token = await getV2Token(
      request,
      API_URL,
      username,
      password,
      scope,
    );

    const r = await request.get(`${API_URL}/v2/_catalog`, {
      headers: {authorization: `Bearer ${v2Token}`},
    });
    expect(r.status()).toBe(200);

    const body = await r.json();
    expect(body.repositories).toContain(`${orgName}/${repoName}`);
  });

  test('referrers with invalid digest returns 400 MANIFEST_INVALID', async ({
    request,
  }) => {
    const scope = `repository:${orgName}/${repoName}:pull,push`;
    const v2Token = await getV2Token(
      request,
      API_URL,
      username,
      password,
      scope,
    );

    const badDigest =
      'sha256:5403064f94b617f7975a19ba4d1a1299fd584397f6ee4393d0e16744ed11aab3';
    const r = await request.get(
      `${API_URL}/v2/${orgName}/${repoName}/referrers/${badDigest}`,
      {
        headers: {authorization: `Bearer ${v2Token}`},
      },
    );
    expect(r.status()).toBe(400);

    const body = await r.json();
    expect(body.errors[0].code).toBe('MANIFEST_INVALID');
  });

  test('delete manifest by digest', async ({request}) => {
    expect(manifestDigest).toBeTruthy();

    const scope = `repository:${orgName}/${repoName}:pull,push`;
    const v2Token = await getV2Token(
      request,
      API_URL,
      username,
      password,
      scope,
    );

    const r = await request.delete(
      `${API_URL}/v2/${orgName}/${repoName}/manifests/${manifestDigest}`,
      {
        headers: {
          authorization: `Bearer ${v2Token}`,
          Accept: DOCKER_MANIFEST_V2,
        },
      },
    );
    expect(r.status()).toBe(202);
  });

  test('delete manifest by tag name', async ({request}) => {
    // Push a new image with a different tag for this deletion test
    await pushImage(orgName, repoName, 'python3', username, password);

    const scope = `repository:${orgName}/${repoName}:pull,push`;
    const v2Token = await getV2Token(
      request,
      API_URL,
      username,
      password,
      scope,
    );

    const r = await request.delete(
      `${API_URL}/v2/${orgName}/${repoName}/manifests/python3`,
      {
        headers: {
          authorization: `Bearer ${v2Token}`,
          Accept: DOCKER_MANIFEST_V2,
        },
      },
    );
    expect(r.status()).toBe(202);
  });
});

// ============================================================================
// V2 Blob Delete
// ============================================================================

test.describe('V2 Blob Delete', {tag: ['@api', '@v2', '@container']}, () => {
  test('delete a blob by digest', async ({
    userContext,
    request,
    cachedContainerAvailable,
    cachedQuayConfig,
  }) => {
    if (!cachedContainerAvailable) return;

    const {username, password} = getTestUsers(cachedQuayConfig).user;
    const api = new ApiClient(userContext.request);

    const orgName = uniqueName('v2blobdel');
    const repoName = uniqueName('repo');

    try {
      await api.createOrganization(orgName, `${orgName}@example.com`);
      await api.createRepository(orgName, repoName, 'public');
      await pushImage(orgName, repoName, 'latest', username, password);

      const scope = `repository:${orgName}/${repoName}:pull,push`;
      const v2Token = await getV2Token(
        userContext.request,
        API_URL,
        username,
        password,
        scope,
      );

      const manifestResp = await userContext.request.get(
        `${API_URL}/v2/${orgName}/${repoName}/manifests/latest`,
        {
          headers: {
            authorization: `Bearer ${v2Token}`,
            Accept: ACCEPT_MANIFESTS,
          },
        },
      );
      expect(manifestResp.status()).toBe(200);
      const manifest = await manifestResp.json();

      const configDigest = manifest.config?.digest;
      expect(configDigest).toBeTruthy();

      const deleteResp = await request.delete(
        `${API_URL}/v2/${orgName}/${repoName}/blobs/${configDigest}`,
        {
          headers: {
            authorization: `Bearer ${v2Token}`,
          },
        },
      );
      expect([202, 404, 405]).toContain(deleteResp.status());
    } finally {
      try {
        await api.deleteRepository(orgName, repoName);
      } catch {
        /* ignore */
      }
      try {
        await api.deleteOrganization(orgName);
      } catch {
        /* ignore */
      }
    }
  });
});

// ============================================================================
// V2 Blob Upload Status
// ============================================================================

test.describe(
  'V2 Blob Upload Status',
  {tag: ['@api', '@v2', '@container']},
  () => {
    test('start blob upload and check upload status', async ({
      userContext,
      request,
      cachedContainerAvailable,
      cachedQuayConfig,
    }) => {
      if (!cachedContainerAvailable) return;

      const {username, password} = getTestUsers(cachedQuayConfig).user;
      const api = new ApiClient(userContext.request);

      const orgName = uniqueName('v2upload');
      const repoName = uniqueName('repo');

      try {
        await api.createOrganization(orgName, `${orgName}@example.com`);
        await api.createRepository(orgName, repoName, 'public');

        const scope = `repository:${orgName}/${repoName}:pull,push`;

        const v2Token = await getV2Token(
          request,
          API_URL,
          username,
          password,
          scope,
        );

        const startResp = await request.post(
          `${API_URL}/v2/${orgName}/${repoName}/blobs/uploads/`,
          {
            headers: {
              authorization: `Bearer ${v2Token}`,
            },
          },
        );
        expect([201, 202]).toContain(startResp.status());

        const location = startResp.headers()['location'] || '';
        const uuidMatch = location.match(/uploads\/([a-f0-9-]+)/);
        expect(uuidMatch).toBeTruthy();
        const uploadUuid = uuidMatch![1];

        const statusResp = await request.get(
          `${API_URL}/v2/${orgName}/${repoName}/blobs/uploads/${uploadUuid}`,
          {
            headers: {
              authorization: `Bearer ${v2Token}`,
            },
          },
        );
        expect([200, 204]).toContain(statusResp.status());
      } finally {
        try {
          await api.deleteRepository(orgName, repoName);
        } catch {
          /* ignore */
        }
        try {
          await api.deleteOrganization(orgName);
        } catch {
          /* ignore */
        }
      }
    });
  },
);

// ============================================================================
// V2 Blob Upload Quota Enforcement
// ============================================================================

test.describe(
  'V2 Blob Upload Quota Enforcement',
  {
    tag: [
      '@api',
      '@v2',
      '@superuser',
      '@feature:QUOTA_MANAGEMENT',
      '@feature:EDIT_QUOTA',
    ],
  },
  () => {
    test(
      'small upload succeeds after an oversized upload is rejected',
      {tag: '@PROJQUAY-12368'},
      async ({api, superuserApi, request, cachedQuayConfig}) => {
        const {username, password} = getTestUsers(cachedQuayConfig).user;
        const org = await api.organization('v2quota');
        const repo = await api.repository(org.name, 'repo');
        const quota = await superuserApi.quota(org.name, 5 * 1024);
        await superuserApi.raw.createQuotaLimit(
          org.name,
          quota.quotaId,
          'Reject',
          100,
        );

        const scope = `repository:${repo.fullName}:pull,push`;
        const v2Token = await getV2Token(
          request,
          API_URL,
          username,
          password,
          scope,
        );
        const headers = {authorization: `Bearer ${v2Token}`};
        const uploadsUrl = `${API_URL}/v2/${repo.fullName}/blobs/uploads/`;

        const oversizedBlob = Buffer.alloc(6 * 1024, 'x');
        const oversizedDigest = `sha256:${createHash('sha256')
          .update(oversizedBlob)
          .digest('hex')}`;
        const startResponse = await request.post(uploadsUrl, {headers});
        expect(startResponse.status()).toBe(202);
        const rejectedUploadUuid =
          startResponse.headers()['docker-upload-uuid'];
        expect(rejectedUploadUuid).toBeTruthy();

        const rejectedUploadUrl = `${uploadsUrl}${rejectedUploadUuid}`;
        const uploadResponse = await request.patch(rejectedUploadUrl, {
          headers: {
            ...headers,
            'Content-Range': '0-6143',
            'Content-Type': 'application/octet-stream',
          },
          data: oversizedBlob,
        });
        expect(uploadResponse.status()).toBe(202);

        const rejectionResponse = await request.put(
          `${rejectedUploadUrl}?digest=${encodeURIComponent(oversizedDigest)}`,
          {headers},
        );
        expect(rejectionResponse.status()).toBe(403);

        const tinyBlob = Buffer.from('z');
        const tinyDigest = `sha256:${createHash('sha256')
          .update(tinyBlob)
          .digest('hex')}`;
        const retryStartResponse = await request.post(uploadsUrl, {headers});
        expect(retryStartResponse.status()).toBe(202);
        const retryUploadUuid =
          retryStartResponse.headers()['docker-upload-uuid'];
        expect(retryUploadUuid).toBeTruthy();

        const retryUploadUrl = `${uploadsUrl}${retryUploadUuid}`;
        const retryPatchResponse = await request.patch(retryUploadUrl, {
          headers: {
            ...headers,
            'Content-Range': '0-0',
            'Content-Type': 'application/octet-stream',
          },
          data: tinyBlob,
        });
        expect(retryPatchResponse.status()).toBe(202);

        const retryPutResponse = await request.put(
          `${retryUploadUrl}?digest=${encodeURIComponent(tinyDigest)}`,
          {headers},
        );
        expect(retryPutResponse.status()).toBe(201);
      },
    );
  },
);

// ============================================================================
// V2 Manifest Validation
// ============================================================================
const OCI_IMAGE_MANIFEST = `application/vnd.oci.image.manifest.v1+json`;
const OCI_IMAGE_CONFIG = `application/vnd.oci.image.config.v1+json`;
const OCI_LAYER = `application/vnd.oci.image.layer.v1.tar`;

function sha256Digest(content: Buffer): string {
  const hash = createHash('sha256').update(content).digest('hex');
  return `sha256:${hash}`;
}

async function uploadBlob(
  request: APIRequestContext,
  repoFullName: string,
  headers: Record<string, string>,
  content: Buffer,
): Promise<{digest: string; size: number}> {
  const uploadsUrl = `${API_URL}/v2/${repoFullName}/blobs/uploads/`;
  const digest = sha256Digest(content);

  const start = await request.post(uploadsUrl, {headers});
  expect(start.status()).toBe(202);
  const uploadUrl = `${uploadsUrl}${start.headers()['docker-upload-uuid']}`;

  const patch = await request.patch(uploadUrl, {
    headers: {
      ...headers,
      'Content-Range': `0-${content.length - 1}`,
      'Content-Type': 'application/octet-stream',
    },
    data: content,
  });
  expect(patch.status()).toBe(202);

  const finish = await request.put(
    `${uploadUrl}?digest=${encodeURIComponent(digest)}`,
    {headers},
  );
  expect(finish.status()).toBe(201);
  return {digest, size: content.length};
}

function ociManifest(
  config: {digest: string; size: number},
  configMediaType: string,
  layer: {digest: string; size: number},
): string {
  return JSON.stringify({
    schemaVersion: 2,
    mediaType: OCI_IMAGE_MANIFEST,
    config: {mediaType: configMediaType, ...config},
    layers: [{mediaType: OCI_LAYER, ...layer}],
  });
}

test.describe('V2 Manifest Validation', {tag: ['@api', '@v2']}, () => {
  test(
    'non-image config labelled as an image config is rejected with a 400 and not stored',
    {tag: '@PROJQUAY-14994'},
    async ({api, request, cachedQuayConfig}) => {
      const {username, password} = getTestUsers(cachedQuayConfig).user;
      const repo = await api.repository(undefined, 'v2validate');

      const v2Token = await getV2Token(
        request,
        API_URL,
        username,
        password,
        `repository:${repo.fullName}:pull,push`,
      );

      const headers = {authorization: `Bearer ${v2Token}`};

      // a config that is valid JSON but not an OCI image config (no rootfs)
      const config = await uploadBlob(
        request,
        repo.fullName,
        headers,
        Buffer.from(
          JSON.stringify({
            kind: 'fbc-example',
            entries: ['a', 'b'],
          }),
        ),
      );
      const layer = await uploadBlob(
        request,
        repo.fullName,
        headers,
        Buffer.from('hello\n'),
      );
      const manifestUrl = (ref: string) =>
        `${API_URL}/v2/${repo.fullName}/manifests/${ref}`;

      // labelled as an image config: ust be rejected before anything is written
      const rejected = await request.put(manifestUrl('rejected'), {
        headers: {...headers, 'Content-Type': OCI_IMAGE_MANIFEST},
        data: ociManifest(config, OCI_IMAGE_CONFIG, layer),
      });

      expect(rejected.status()).toBe(400);
      const [error] = (await rejected.json()).errors;
      expect(error.code).toBe('MANIFEST_INVALID');
      expect(error.detail.message).toContain("'rootfs' is a required property");

      const rejectedTag = await request.get(manifestUrl('rejected'), {
        headers: {...headers, Accept: OCI_IMAGE_MANIFEST},
      });
      expect(rejectedTag.status()).toBe(404);

      // the same config under its own artifact media type is accepted.
      const artifactManifest = ociManifest(
        config,
        'application/vnd.example.fbc.config.v1+json',
        layer,
      );
      const accepted = await request.put(manifestUrl('accepted'), {
        headers: {...headers, 'Content-Type': OCI_IMAGE_MANIFEST},
        data: artifactManifest,
      });
      expect(accepted.status()).toBe(201);

      // verify that the tag is available
      const acceptedTag = await request.get(manifestUrl('accepted'), {
        headers: {...headers, Accept: OCI_IMAGE_MANIFEST},
      });

      expect(acceptedTag.status()).toBe(200);
      expect(acceptedTag.headers()['docker-content-digest']).toBe(
        sha256Digest(Buffer.from(artifactManifest)),
      );
    },
  );
});

// ============================================================================
// V2 Invalid Bearer Token (QUAYIO-2183)
// ============================================================================

test.describe('V2 Invalid Bearer Token', {tag: ['@api', '@v2']}, () => {
  test('malformed bearer token returns 401', async ({request}) => {
    const resp = await request.get(`${API_URL}/v2/`, {
      headers: {authorization: 'Bearer invalidtokenvalue'},
    });
    expect(resp.status()).toBe(401);
  });

  test('garbage authorization header returns 401', async ({request}) => {
    const resp = await request.get(`${API_URL}/v2/`, {
      headers: {authorization: 'Bearer: notavalidformat'},
    });
    expect(resp.status()).toBe(401);
  });
});

// ============================================================================
// V2 Auth credential and scope enforcement
// ============================================================================

test.describe(
  'V2 Auth credential and scope enforcement',
  {tag: ['@api', '@v2', '@auth:Database', '@superuser']},
  () => {
    // userClient is listed before api so api's cleanup (which revokes the app
    // token through userClient) runs while userClient is still alive.
    test('refuses bad credentials, rotated and revoked tokens, and push for a read-only robot', async ({
      userClient,
      api,
      freshUser,
      request,
    }) => {
      const org = await api.organization('v2authz');
      const repo = await api.repository(org.name, 'repo');
      const robot = await api.robot(org.name, 'reader');
      await api.repositoryPermission(
        org.name,
        repo.name,
        'user',
        robot.fullName,
        'read',
      );

      const scope = `repository:${repo.fullName}:pull,push`;
      const v2Auth = (username: string, password: string) =>
        request.get(
          `${API_URL}/v2/auth?${new URLSearchParams({
            service: new URL(API_URL).host,
            scope,
          })}`,
          {
            headers: {
              Authorization: `Basic ${Buffer.from(
                `${username}:${password}`,
              ).toString('base64')}`,
            },
          },
        );

      // A fresh user rather than testuser: a failed login opens a backoff
      // window for that user, which would 429 parallel sign-ins.
      const badLogin = await v2Auth(freshUser.user.username, 'wrong-password');
      expect(badLogin.status()).toBe(401);
      expect((await badLogin.json()).errors[0].code).toBe('UNAUTHORIZED');

      const robotLogin = await v2Auth(robot.fullName, robot.token);
      expect(robotLogin.status()).toBe(200);
      const robotToken = (await robotLogin.json()).token;

      const upload = await request.post(
        `${API_URL}/v2/${repo.fullName}/blobs/uploads/`,
        {headers: {authorization: `Bearer ${robotToken}`}},
      );
      expect(upload.status()).toBe(401);
      expect((await upload.json()).errors[0].code).toBe('UNAUTHORIZED');

      const claims = JSON.parse(
        Buffer.from(robotToken.split('.')[1], 'base64url').toString(),
      );
      expect(claims.access).toEqual([
        {type: 'repository', name: repo.fullName, actions: ['pull']},
      ]);

      const regenerate = await userClient.post(
        `/api/v1/organization/${org.name}/robots/${robot.shortname}/regenerate`,
      );
      expect(regenerate.status()).toBe(200);
      const newRobotToken = (await regenerate.json()).token;
      expect(newRobotToken).not.toBe(robot.token);
      expect((await v2Auth(robot.fullName, robot.token)).status()).toBe(401);
      expect((await v2Auth(robot.fullName, newRobotToken)).status()).toBe(200);

      const created = await userClient.post('/api/v1/user/apptoken', {
        title: uniqueName('v2auth'),
      });
      expect(created.status()).toBe(200);
      const appToken = (await created.json()).token;
      api.trackAppToken(appToken.uuid, () =>
        userClient.delete(`/api/v1/user/apptoken/${appToken.uuid}`),
      );
      expect((await v2Auth('$app', appToken.token_code)).status()).toBe(200);

      const revoke = await userClient.delete(
        `/api/v1/user/apptoken/${appToken.uuid}`,
      );
      expect(revoke.status()).toBe(204);
      expect((await v2Auth('$app', appToken.token_code)).status()).toBe(401);
    });
  },
);

// ============================================================================
// V2 Auth via POST
// ============================================================================

test.describe('V2 Auth POST', {tag: ['@api', '@v2']}, () => {
  test('POST /v2/auth is not allowed; token auth is GET only', async ({
    request,
    cachedQuayConfig,
  }) => {
    const {username, password} = getTestUsers(cachedQuayConfig).user;

    const params = new URLSearchParams({
      service: new URL(API_URL).host,
    });

    const resp = await request.post(`${API_URL}/v2/auth?${params.toString()}`, {
      headers: {
        Authorization: `Basic ${Buffer.from(`${username}:${password}`).toString(
          'base64',
        )}`,
      },
    });
    expect(resp.status()).toBe(405);
    const allow = (resp.headers()['allow'] ?? '')
      .split(',')
      .map((m) => m.trim());
    expect(allow).toContain('GET');
    expect(allow).not.toContain('POST');
  });
});
