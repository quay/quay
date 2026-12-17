import {test, expect, type TestApi} from '../../fixtures';

async function createMirror(
  api: TestApi,
  source: string,
  architectures: string[] = [],
) {
  const org = await api.organization('incrsyncorg');
  const repo = await api.repository(org.name, 'incrsyncrepo');
  const robot = await api.robot(org.name, 'incrsyncbot');
  await api.setMirrorState(org.name, repo.name);

  const syncStartDate = new Date();
  syncStartDate.setMinutes(syncStartDate.getMinutes() + 5);
  await api.raw.createMirrorConfig(org.name, repo.name, {
    external_reference: source,
    architecture_filter: architectures,
    sync_interval: 86400,
    sync_start_date: syncStartDate.toISOString().replace(/\.\d{3}Z$/, 'Z'),
    root_rule: {rule_kind: 'tag_glob_csv', rule_value: ['latest']},
    robot_username: robot.fullName,
    skopeo_timeout_interval: 300,
    is_enabled: true,
    verify_tls: true,
  });

  const sync = async () => {
    await api.raw.triggerMirrorSync(org.name, repo.name);
    await expect
      .poll(
        async () => {
          const cfg = await api.raw.getMirrorConfig(org.name, repo.name);
          if (cfg?.sync_status === 'FAIL') {
            throw new Error('Mirror sync failed');
          }
          return cfg?.sync_status;
        },
        {timeout: 120_000, intervals: [5_000, 10_000, 15_000]},
      )
      .toBe('SUCCESS');
  };

  return {org, repo, sync};
}

test.describe(
  'Mirror incremental sync (PROJQUAY-13193)',
  {tag: ['@api', '@feature:REPO_MIRROR', '@mirror-incremental-sync']},
  () => {
    test('unchanged sync skips the copy and preserves tag history and Last Modified', async ({
      api,
      userClient,
    }) => {
      test.setTimeout(300_000);

      const {org, repo, sync} = await createMirror(api, 'quay.io/quay/busybox');

      const history = async () => {
        const {tags} = await api.raw.getTags(org.name, repo.name, {
          specificTag: 'latest',
          onlyActiveTags: false,
        });
        return tags.map(
          ({manifest_digest, start_ts, last_modified, end_ts}) => ({
            manifest_digest,
            start_ts,
            last_modified,
            end_ts,
          }),
        );
      };

      // The worker emits a tag success event for each copy, even if the
      // resulting digest is identical. A skipped tag only has a sync event.
      const copyCount = async () => {
        const response = await userClient.get(
          `/api/v1/repository/${org.name}/${repo.name}/logs`,
        );
        expect(response.ok()).toBeTruthy();
        const {logs} = await response.json();
        return logs.filter(
          (log: {kind: string}) => log.kind === 'repo_mirror_sync_tag_success',
        ).length;
      };

      await sync();
      const before = await history();
      expect(before).toHaveLength(1);
      expect(before[0].manifest_digest).toBeTruthy();
      expect(before[0].start_ts).toBeTruthy();
      expect(before[0].last_modified).toBeTruthy();
      expect(await copyCount()).toBe(1);

      await sync();
      expect(await history()).toEqual(before);
      expect(await copyCount()).toBe(1);
    });

    test(
      'clearing the architecture filter backfills missing child manifests',
      {tag: '@feature:SPARSE_INDEX'},
      async ({api, userClient}) => {
        test.setTimeout(300_000);
        const {org, repo, sync} = await createMirror(
          api,
          'quay.io/prometheus/busybox',
          ['amd64'],
        );
        const manifest = (digest: string) =>
          userClient.get(
            `/api/v1/repository/${org.name}/${repo.name}/manifest/${digest}`,
          );

        await sync();
        const {tags} = await api.raw.getTags(org.name, repo.name, {
          specificTag: 'latest',
        });
        const index = await manifest(tags[0].manifest_digest);
        expect(index.status()).toBe(200);
        const {manifests} = JSON.parse((await index.json()).manifest_data);
        const arm64 = manifests.find(
          (entry: {platform?: {architecture?: string}}) =>
            entry.platform?.architecture === 'arm64',
        );
        expect(arm64).toBeDefined();
        expect((await manifest(arm64.digest)).status()).toBe(404);

        await api.raw.updateMirrorConfig(org.name, repo.name, {
          architecture_filter: [],
        });
        await sync();
        expect((await manifest(arm64.digest)).status()).toBe(200);
      },
    );
  },
);
