/**
 * Playwright Custom Fixtures
 *
 * Provides pre-authenticated contexts for different user roles.
 * Tests can extend these fixtures to get logged-in sessions.
 *
 * @example
 * ```typescript
 * import { test, expect } from '../fixtures';
 *
 * test('can view organization', async ({ authenticatedPage }) => {
 *   await authenticatedPage.goto('/organization');
 *   await expect(authenticatedPage.getByText('Organizations')).toBeVisible();
 * });
 *
 * test('superuser can manage users', async ({ superuserPage }) => {
 *   await superuserPage.goto('/superuser');
 *   await expect(superuserPage.getByText('Users')).toBeVisible();
 * });
 * ```
 */

import {
  test as base,
  expect,
  Page,
  APIRequestContext,
  APIResponse,
  BrowserContext,
} from '@playwright/test';
import {uniqueName} from './utils/test-utils';
import {TEST_USERS, TEST_USERS_OIDC, TEST_USERS_LDAP} from './global-setup';
import {API_URL, BASE_URL} from './utils/config';
import {requestCsrfToken} from './utils/api/csrf';
import {
  ApiClient,
  ApiRequestError,
  AutoPrunePolicy,
  PrototypeRole,
  RawApiClient,
  RepositoryVisibility,
  ServiceKey,
  TeamRole,
} from './utils/api';
import {isContainerRuntimeAvailable, isHelmAvailable} from './utils/container';
import {WebhookReceiver} from './utils/webhook';
import {
  attachFailureArtifacts,
  newTraceContext,
  shouldCollect,
  TraceContext,
} from './utils/failure-artifacts';
import {proxyOptionFromEnv} from './utils/proxy';
import {
  installTraceparentPatch,
  patchBrowserNewContext,
} from './utils/trace-context';

// Proxy for standalone APIRequestContexts created below. These do not inherit
// `use.proxy` from the config, so when Quay is reachable only through a proxy
// (bare-metal CI) they must be configured explicitly. undefined (the local-dev
// default) means no proxy.
const REQUEST_PROXY = proxyOptionFromEnv();

// ============================================================================
// TestApi: Auto-cleanup API client for tests
// ============================================================================

/**
 * Cleanup action to run after test completes
 */
type CleanupAction = () => Promise<void>;

/**
 * Created organization info
 */
export interface CreatedOrg {
  name: string;
  email: string;
}

/**
 * Created repository info
 */
export interface CreatedRepo {
  namespace: string;
  name: string;
  fullName: string;
}

/**
 * Created team info
 */
export interface CreatedTeam {
  orgName: string;
  name: string;
}

/**
 * Created robot info
 */
export interface CreatedRobot {
  orgName: string;
  shortname: string;
  fullName: string;
  token: string;
}

/**
 * Created message info
 */
export interface CreatedMessage {
  uuid: string;
  content: string;
  severity: 'info' | 'warning' | 'error';
}

/**
 * Created user info
 */
export interface CreatedUser {
  username: string;
  email: string;
  password: string;
}

/**
 * Created service key info
 */
export interface CreatedServiceKey {
  kid: string;
  service: string;
  name?: string;
  expiration?: number;
}

/**
 * Created quota info
 */
export interface CreatedQuota {
  orgName: string;
  quotaId: string;
  limitBytes: number;
}

/**
 * Created build info
 */
export interface CreatedBuild {
  namespace: string;
  repoName: string;
  buildId: string;
}

/**
 * Created OAuth application info
 */
export interface CreatedOAuthApp {
  orgName: string;
  name: string;
  clientId: string;
  clientSecret?: string;
}

/**
 * Created immutability policy info
 */
export interface CreatedImmutabilityPolicy {
  uuid: string;
  tagPattern: string;
  tagPatternMatches: boolean;
}

/**
 * API client with auto-cleanup tracking.
 *
 * All resources created via this client are automatically
 * cleaned up when the test completes (even on failure).
 *
 * @example
 * ```typescript
 * test('my test', async ({api}) => {
 *   const org = await api.organization();
 *   const repo = await api.repository(org.name);
 *   // After test: auto-deletes repo, then org (reverse order)
 * });
 * ```
 */
export class TestApi {
  private client: ApiClient;
  private cleanupStack: CleanupAction[] = [];
  private defaultNamespace: string;

  constructor(client: ApiClient, defaultNamespace: string) {
    this.client = client;
    this.defaultNamespace = defaultNamespace;
  }

  /**
   * Access the underlying ApiClient for operations
   * that don't need auto-cleanup tracking
   */
  get raw(): ApiClient {
    return this.client;
  }

  /**
   * Create a unique organization.
   * Automatically deleted after test.
   */
  async organization(namePrefix = 'org', email?: string): Promise<CreatedOrg> {
    const name = uniqueName(namePrefix);
    const orgEmail = email ?? `${name}@example.com`;

    await this.client.createOrganization(name, orgEmail);

    this.cleanupStack.push(async () => {
      try {
        await this.client.deleteOrganization(name);
      } catch {
        /* ignore cleanup errors */
      }
    });

    return {name, email: orgEmail};
  }

  /**
   * Create a unique repository.
   * Automatically deleted after test.
   *
   * @param namespace - Organization or username (defaults to test user)
   */
  async repository(
    namespace?: string,
    namePrefix = 'repo',
    visibility: RepositoryVisibility = 'private',
  ): Promise<CreatedRepo> {
    const ns = namespace ?? this.defaultNamespace;
    const name = uniqueName(namePrefix);

    await this.client.createRepository(ns, name, visibility);

    this.cleanupStack.push(async () => {
      try {
        await this.client.deleteRepository(ns, name);
      } catch {
        /* ignore cleanup errors */
      }
    });

    return {
      namespace: ns,
      name,
      fullName: `${ns}/${name}`,
    };
  }

  /**
   * Create a repository with an exact name (supports multi-segment names like "release/installer").
   * Automatically deleted after test.
   *
   * @param namespace - Organization or username
   * @param name - Exact repository name (can contain "/" for multi-segment)
   * @param visibility - Repository visibility (default: private)
   *
   * @example
   * ```typescript
   * // Create a multi-segment repository
   * const repo = await api.repositoryWithName('myorg', 'release/installer');
   * ```
   */
  async repositoryWithName(
    namespace: string,
    name: string,
    visibility: RepositoryVisibility = 'private',
  ): Promise<CreatedRepo> {
    await this.client.createRepository(namespace, name, visibility);

    this.cleanupStack.push(async () => {
      try {
        await this.client.deleteRepository(namespace, name);
      } catch {
        /* ignore cleanup errors */
      }
    });

    return {
      namespace,
      name,
      fullName: `${namespace}/${name}`,
    };
  }

  /**
   * Create a team in an organization.
   * Automatically deleted after test.
   */
  async team(
    orgName: string,
    namePrefix = 'team',
    role: TeamRole = 'member',
  ): Promise<CreatedTeam> {
    const name = uniqueName(namePrefix);

    await this.client.createTeam(orgName, name, role);

    this.cleanupStack.push(async () => {
      try {
        await this.client.deleteTeam(orgName, name);
      } catch {
        /* ignore cleanup errors */
      }
    });

    return {orgName, name};
  }

  /**
   * Add a member to a team.
   * Automatically removed after test.
   */
  async teamMember(
    orgName: string,
    teamName: string,
    memberName: string,
  ): Promise<{orgName: string; teamName: string; memberName: string}> {
    await this.client.addTeamMember(orgName, teamName, memberName);

    this.cleanupStack.push(async () => {
      try {
        await this.client.removeTeamMember(orgName, teamName, memberName);
      } catch {
        /* ignore cleanup errors */
      }
    });

    return {orgName, teamName, memberName};
  }

  /**
   * Accept a pending team invite for an organization when the deployment
   * requires invitations for users not already in that organization.
   */
  async acceptTeamInviteForOrganization(orgName: string): Promise<void> {
    const {notifications} = await this.client.getUserNotifications(1000);
    const invite = notifications.find(
      (notification) =>
        notification.kind === 'org_team_invite' &&
        notification.metadata.org === orgName,
    );

    if (invite?.metadata.code) {
      await this.client.acceptTeamInvite(invite.metadata.code);
    }
  }

  /**
   * Create a robot account in an organization.
   * Automatically deleted after test.
   */
  async robot(
    orgName: string,
    namePrefix = 'bot',
    description = '',
  ): Promise<CreatedRobot> {
    // Robot names can't have dashes, only underscores
    const shortname = uniqueName(namePrefix).replace(/-/g, '_');

    const result = await this.client.createRobot(
      orgName,
      shortname,
      description,
    );

    this.cleanupStack.push(async () => {
      try {
        await this.client.deleteRobot(orgName, shortname);
      } catch {
        /* ignore cleanup errors */
      }
    });

    return {
      orgName,
      shortname,
      fullName: `${orgName}+${shortname}`,
      token: result.token,
    };
  }

  /**
   * Set repository to MIRROR state.
   * (No cleanup needed - deleting repo handles it)
   */
  async setMirrorState(namespace: string, repoName: string): Promise<void> {
    await this.client.changeRepositoryState(namespace, repoName, 'MIRROR');
  }

  /**
   * Create a default permission (prototype).
   * Automatically deleted after test.
   */
  async prototype(
    orgName: string,
    role: PrototypeRole,
    delegate: {name: string; kind: 'user' | 'team'},
    activatingUser?: {name: string},
  ): Promise<{id: string}> {
    const result = await this.client.createPrototype(
      orgName,
      role,
      delegate,
      activatingUser,
    );

    this.cleanupStack.push(async () => {
      try {
        await this.client.deletePrototype(orgName, result.id);
      } catch {
        /* ignore cleanup errors */
      }
    });

    return result;
  }

  /**
   * Add a permission to a repository.
   * Automatically deleted after test.
   *
   * @param namespace - Organization or username that owns the repository
   * @param repoName - Repository name
   * @param entityType - Type of entity ('user' for users/robots, 'team' for teams)
   * @param entityName - Name of the entity (username, robot fullName like "org+bot", or team name)
   * @param role - Permission level ('read', 'write', or 'admin')
   */
  async repositoryPermission(
    namespace: string,
    repoName: string,
    entityType: 'user' | 'team',
    entityName: string,
    role: PrototypeRole = 'read',
  ): Promise<{
    namespace: string;
    repoName: string;
    entityType: 'user' | 'team';
    entityName: string;
  }> {
    await this.client.addRepositoryPermission(
      namespace,
      repoName,
      entityType,
      entityName,
      role,
    );

    this.cleanupStack.push(async () => {
      try {
        await this.client.deleteRepositoryPermission(
          namespace,
          repoName,
          entityType,
          entityName,
        );
      } catch {
        /* ignore cleanup errors - permission may already be deleted */
      }
    });

    return {namespace, repoName, entityType, entityName};
  }

  /**
   * Create a notification for a repository.
   * Automatically deleted after test.
   */
  async notification(
    namespace: string,
    repoName: string,
    event: string,
    method: string,
    config: Record<string, unknown>,
    title?: string,
  ): Promise<{uuid: string; namespace: string; repoName: string}> {
    const result = await this.client.createRepositoryNotification(
      namespace,
      repoName,
      event,
      method,
      config,
      {},
      title,
    );

    this.cleanupStack.push(async () => {
      try {
        await this.client.deleteRepositoryNotification(
          namespace,
          repoName,
          result.uuid,
        );
      } catch {
        /* ignore cleanup errors - notification may already be deleted */
      }
    });

    return {uuid: result.uuid, namespace, repoName};
  }

  /**
   * Create a namespace notification for an organization.
   * Automatically deleted after test.
   */
  async namespaceNotification(
    orgName: string,
    event: string,
    method: string,
    config: Record<string, unknown>,
    eventConfig: Record<string, unknown> = {},
    title?: string,
  ): Promise<{uuid: string; orgName: string}> {
    const result = await this.client.createNamespaceNotification(
      orgName,
      event,
      method,
      config,
      eventConfig,
      title,
    );

    this.cleanupStack.push(async () => {
      try {
        await this.client.deleteNamespaceNotification(orgName, result.uuid);
      } catch {
        /* ignore cleanup errors - notification may already be deleted */
      }
    });

    return {uuid: result.uuid, orgName};
  }

  /**
   * Create a namespace notification for the authenticated user.
   * Automatically deleted after test.
   */
  async userNamespaceNotification(
    event: string,
    method: string,
    config: Record<string, unknown>,
    eventConfig: Record<string, unknown> = {},
    title?: string,
  ): Promise<{uuid: string}> {
    const result = await this.client.createUserNamespaceNotification(
      event,
      method,
      config,
      eventConfig,
      title,
    );

    this.cleanupStack.push(async () => {
      try {
        await this.client.deleteUserNamespaceNotification(result.uuid);
      } catch {
        /* ignore cleanup errors - notification may already be deleted */
      }
    });

    return {uuid: result.uuid};
  }

  /**
   * Create a global message.
   * Automatically deleted after test.
   * (Superuser only)
   */
  async message(
    content: string,
    severity: 'info' | 'warning' | 'error' = 'info',
  ): Promise<CreatedMessage> {
    const result = await this.client.createMessage(content, severity);

    this.cleanupStack.push(async () => {
      try {
        await this.client.deleteMessage(result.uuid);
      } catch {
        /* ignore cleanup errors */
      }
    });

    return {
      uuid: result.uuid,
      content: result.content,
      severity: result.severity,
    };
  }

  /**
   * Create a user as superuser.
   * Automatically deleted after test.
   * (Superuser only - uses superuser API for creation and deletion)
   *
   * Note: The password is auto-generated by the server and returned.
   */
  async user(namePrefix = 'user'): Promise<CreatedUser> {
    const username = uniqueName(namePrefix);
    const email = `${username}@example.com`;

    const result = await this.client.createUserAsSuperuser(username, email);

    this.cleanupStack.push(async () => {
      try {
        await this.client.deleteUser(username);
      } catch {
        /* ignore cleanup errors */
      }
    });

    return {username, email, password: result.password};
  }

  /**
   * Create a service key.
   * Automatically deleted after test.
   * (Superuser only)
   *
   * @param service - Service name (must match [a-z0-9_]+ pattern)
   * @param name - Optional friendly name for the key
   * @param expiration - Optional expiration timestamp (unix epoch seconds)
   */
  async serviceKey(
    service: string,
    name?: string,
    expiration?: number,
  ): Promise<CreatedServiceKey> {
    const result: ServiceKey = await this.client.createServiceKey(
      service,
      name,
      expiration,
    );

    this.cleanupStack.push(async () => {
      try {
        await this.client.deleteServiceKey(result.kid);
      } catch {
        /* ignore cleanup errors */
      }
    });

    return {
      kid: result.kid,
      service: result.service,
      name: result.name,
      expiration:
        typeof result.expiration_date === 'number'
          ? result.expiration_date
          : undefined,
    };
  }

  /**
   * Create a quota for an organization.
   * Automatically deleted after test.
   *
   * @param orgName - Organization name
   * @param limitBytes - Quota limit in bytes (default: 10 GiB)
   */
  async quota(
    orgName: string,
    limitBytes = 10737418240, // 10 GiB default
  ): Promise<CreatedQuota> {
    await this.client.createOrganizationQuota(orgName, limitBytes);

    // Fetch quota to get the ID
    const quotas = await this.client.getOrganizationQuota(orgName);
    if (quotas.length === 0) {
      throw new Error(`Failed to create quota for ${orgName}`);
    }
    const quotaId = quotas[0].id;

    this.cleanupStack.push(async () => {
      try {
        await this.client.deleteOrganizationQuota(orgName, quotaId);
      } catch {
        /* ignore cleanup errors */
      }
    });

    return {orgName, quotaId, limitBytes};
  }

  /**
   * Create a quota for a user namespace using superuser API.
   * Automatically deleted after test.
   *
   * @param username - Username for the user namespace
   * @param limitBytes - Quota limit in bytes (default: 10 GiB)
   */
  async userQuota(
    username: string,
    limitBytes = 10737418240, // 10 GiB default
  ): Promise<CreatedQuota> {
    await this.client.createUserQuotaSuperuser(username, limitBytes);

    // Fetch quota to get the ID
    const quotas = await this.client.getUserQuotaSuperuser(username);
    if (quotas.length === 0) {
      throw new Error(`Failed to create quota for user ${username}`);
    }
    const quotaId = quotas[0].id;

    this.cleanupStack.push(async () => {
      try {
        await this.client.deleteUserQuotaSuperuser(username, quotaId);
      } catch {
        /* ignore cleanup errors */
      }
    });

    return {orgName: username, quotaId, limitBytes};
  }

  /**
   * Start a Dockerfile build for a repository.
   * Creates a simple build that will appear in the Recent Builds section.
   * No cleanup needed as builds are tied to the repository lifecycle.
   *
   * @param namespace - Organization or username that owns the repository
   * @param repoName - Repository name
   * @param dockerfileContent - Optional Dockerfile content (defaults to 'FROM scratch')
   */
  async build(
    namespace: string,
    repoName: string,
    dockerfileContent = 'FROM scratch\n',
    dockerTags: string[] = [],
    pullRobot?: string,
  ): Promise<CreatedBuild> {
    const result = await this.client.startDockerfileBuild(
      namespace,
      repoName,
      dockerfileContent,
      dockerTags,
      pullRobot,
    );

    // No cleanup needed - builds are deleted when the repository is deleted
    return {
      namespace,
      repoName,
      buildId: result.id,
    };
  }

  /**
   * Create an immutability policy for an organization.
   * Automatically deleted after test.
   *
   * @param orgName - Organization name
   * @param tagPattern - Regex pattern to match tag names
   * @param tagPatternMatches - If true, matching tags are immutable. If false, non-matching are immutable (default: true)
   */
  async orgImmutabilityPolicy(
    orgName: string,
    tagPattern: string,
    tagPatternMatches = true,
  ): Promise<CreatedImmutabilityPolicy & {orgName: string}> {
    const result = await this.client.createOrgImmutabilityPolicy(orgName, {
      tagPattern,
      tagPatternMatches,
    });

    this.cleanupStack.push(async () => {
      try {
        await this.client.deleteOrgImmutabilityPolicy(orgName, result.uuid);
      } catch {
        /* ignore cleanup errors */
      }
    });

    return {
      uuid: result.uuid,
      tagPattern,
      tagPatternMatches,
      orgName,
    };
  }

  /**
   * Create an immutability policy for a repository.
   * Automatically deleted after test.
   *
   * @param namespace - Organization or username that owns the repository
   * @param repoName - Repository name
   * @param tagPattern - Regex pattern to match tag names
   * @param tagPatternMatches - If true, matching tags are immutable. If false, non-matching are immutable (default: true)
   */
  async repoImmutabilityPolicy(
    namespace: string,
    repoName: string,
    tagPattern: string,
    tagPatternMatches = true,
  ): Promise<
    CreatedImmutabilityPolicy & {namespace: string; repoName: string}
  > {
    const result = await this.client.createRepoImmutabilityPolicy(
      namespace,
      repoName,
      {tagPattern, tagPatternMatches},
    );

    this.cleanupStack.push(async () => {
      try {
        await this.client.deleteRepoImmutabilityPolicy(
          namespace,
          repoName,
          result.uuid,
        );
      } catch {
        /* ignore cleanup errors */
      }
    });

    return {
      uuid: result.uuid,
      tagPattern,
      tagPatternMatches,
      namespace,
      repoName,
    };
  }

  /**
   * Create an auto-prune policy for an organization.
   * Automatically deleted after test.
   */
  async orgAutoPrunePolicy(
    orgName: string,
    policy: AutoPrunePolicy,
  ): Promise<{uuid: string; orgName: string}> {
    const result = await this.client.createOrgAutoPrunePolicy(orgName, policy);

    this.cleanupStack.push(async () => {
      try {
        await this.client.deleteOrgAutoPrunePolicy(orgName, result.uuid);
      } catch {
        /* ignore cleanup errors */
      }
    });

    return {uuid: result.uuid, orgName};
  }

  /**
   * Create an auto-prune policy for a repository.
   * Automatically deleted after test.
   */
  async repoAutoPrunePolicy(
    namespace: string,
    repoName: string,
    policy: AutoPrunePolicy,
  ): Promise<{uuid: string; namespace: string; repoName: string}> {
    const result = await this.client.createRepoAutoPrunePolicy(
      namespace,
      repoName,
      policy,
    );

    this.cleanupStack.push(async () => {
      try {
        await this.client.deleteRepoAutoPrunePolicy(
          namespace,
          repoName,
          result.uuid,
        );
      } catch {
        /* ignore cleanup errors */
      }
    });

    return {uuid: result.uuid, namespace, repoName};
  }

  /**
   * Create an auto-prune policy for the current user.
   * Automatically deleted after test.
   */
  async userAutoPrunePolicy(policy: AutoPrunePolicy): Promise<{uuid: string}> {
    const result = await this.client.createUserAutoPrunePolicy(policy);

    this.cleanupStack.push(async () => {
      try {
        await this.client.deleteUserAutoPrunePolicy(result.uuid);
      } catch {
        /* ignore cleanup errors */
      }
    });

    return {uuid: result.uuid};
  }

  /**
   * Create an OAuth application in an organization.
   * Automatically deleted after test.
   */
  async oauthApplication(
    orgName: string,
    namePrefix = 'oauth-app',
  ): Promise<CreatedOAuthApp> {
    const name = uniqueName(namePrefix);

    const result = await this.client.createOAuthApplication(orgName, name);

    this.cleanupStack.push(async () => {
      try {
        await this.client.deleteOAuthApplication(orgName, result.client_id);
      } catch {
        /* ignore cleanup errors */
      }
    });

    return {
      orgName,
      name,
      clientId: result.client_id,
      clientSecret: result.client_secret,
    };
  }

  /**
   * Track an app token created via another client (e.g. a per-test
   * RawApiClient) for cleanup. Unlike the other tracked resources, a failed
   * revoke throws instead of being swallowed, since a silently failed
   * delete leaves a live token with no other cleanup path to catch it.
   * A 404 means the token is already gone (e.g. the test revoked it
   * itself), which is the desired end state, not a failure.
   */
  trackAppToken(uuid: string, deleteFn: () => Promise<APIResponse>): void {
    this.cleanupStack.push(async () => {
      const r = await deleteFn();
      if (!r.ok() && r.status() !== 404) {
        throw new Error(`Failed to revoke app token ${uuid}: ${r.status()}`);
      }
    });
  }

  /**
   * Run all cleanup actions in reverse order.
   * Called automatically by fixture teardown.
   */
  async cleanup(): Promise<void> {
    // Run in reverse order (LIFO). Every action runs even if an earlier one
    // throws, so one failed revoke can't strand resources registered before
    // it; the first error is rethrown once cleanup is otherwise complete.
    let firstError: unknown;
    let action = this.cleanupStack.pop();
    while (action) {
      try {
        await action();
      } catch (err) {
        firstError ??= err;
      }
      action = this.cleanupStack.pop();
    }
    if (firstError !== undefined) {
      throw firstError;
    }
  }
}

// ============================================================================
// Quay Config Types
// ============================================================================

/**
 * Known Quay feature flags that can be enabled/disabled
 */
export type QuayFeature =
  | 'EXTENDED_REPOSITORY_NAMES'
  | 'ANONYMOUS_ACCESS'
  | 'BILLING'
  | 'QUOTA_MANAGEMENT'
  | 'EDIT_QUOTA'
  | 'AUTO_PRUNE'
  | 'PROXY_CACHE'
  | 'REPO_MIRROR'
  | 'ORG_MIRROR'
  | 'SECURITY_SCANNER'
  | 'CHANGE_TAG_EXPIRATION'
  | 'USER_METADATA'
  | 'MAILING'
  | 'IMAGE_EXPIRY_TRIGGER'
  | 'SUPERUSERS_FULL_ACCESS'
  | 'IMMUTABLE_TAGS'
  | 'SPARSE_INDEX'
  | 'TEAM_SYNCING'
  | 'DIRECT_LOGIN'
  | 'NONSUPERUSER_TEAM_SYNCING_SETUP'
  | 'BUILD_SUPPORT'
  | 'STORAGE_REPLICATION'
  | 'SPAM_DETECTION'
  | 'SUPER_USERS'
  | 'ROBOT_API_TOKENS'
  | 'ROBOT_API_TOKEN_EXCHANGE'
  | 'IMAGE_PULL_STATS'
  | 'IMAGE_PULL_STATS_AUTO_REFRESH';

/**
 * Quay configuration from /config endpoint
 */
export interface QuayConfig {
  features: Partial<Record<QuayFeature, boolean>>;
  config: Record<string, unknown>;
  external_login?: Array<{id: string; title: string; icon?: string}>;
  registry_state?: 'normal' | 'readonly';
  /** "Quay <version>"; empty when BILLING is enabled (see endpoints/web.py). */
  version_number?: string;
}

/**
 * Helper to skip tests when required features are not enabled.
 * Returns a tuple that can be spread into test.skip()
 *
 * @example
 * ```typescript
 * test('requires billing', async ({ quayConfig }) => {
 *   test.skip(...skipUnlessFeature(quayConfig, 'BILLING'));
 *   // test code...
 * });
 *
 * test('requires multiple features', async ({ quayConfig }) => {
 *   test.skip(...skipUnlessFeature(quayConfig, 'QUOTA_MANAGEMENT', 'EDIT_QUOTA'));
 *   // test code...
 * });
 * ```
 */
export function skipUnlessFeature(
  config: QuayConfig | null,
  ...features: QuayFeature[]
): [boolean, string] {
  const missing = features.filter((f) => !config?.features?.[f]);
  if (missing.length === 0) return [false, ''];
  return [true, `Required feature(s) not enabled: ${missing.join(', ')}`];
}

/**
 * Known Quay authentication types
 */
export type QuayAuthType =
  | 'Database'
  | 'LDAP'
  | 'OIDC'
  | 'AppToken'
  | 'Keystone';

/**
 * Helper to skip tests when the auth type is not one of the allowed types.
 * Returns a tuple that can be spread into test.skip()
 *
 * @example
 * ```typescript
 * test('requires Database auth', async ({ quayConfig }) => {
 *   test.skip(...skipUnlessAuthType(quayConfig, 'Database'));
 *   // test code...
 * });
 *
 * test('requires Database or AppToken', async ({ quayConfig }) => {
 *   test.skip(...skipUnlessAuthType(quayConfig, 'Database', 'AppToken'));
 *   // test code...
 * });
 * ```
 */
export function skipUnlessAuthType(
  config: QuayConfig | null,
  ...allowedTypes: QuayAuthType[]
): [boolean, string] {
  const authType = config?.config?.AUTHENTICATION_TYPE as string | undefined;
  if (!authType) return [true, 'Auth type not available in config'];
  if (allowedTypes.includes(authType as QuayAuthType)) return [false, ''];
  return [
    true,
    `Auth type '${authType}' not in allowed types: ${allowedTypes.join(', ')}`,
  ];
}

export function getTestUsers(config?: QuayConfig | null) {
  const authType = config?.config?.AUTHENTICATION_TYPE;
  if (authType === 'OIDC') return TEST_USERS_OIDC;
  if (authType === 'LDAP') return TEST_USERS_LDAP;
  return TEST_USERS;
}

export type IsolatedUserSlot =
  | 'quota'
  | 'prune-count'
  | 'prune-age'
  | 'prune-both'
  | 'logout-success'
  | 'logout-error'
  | 'logout-access'
  | 'metadata-submit'
  | 'metadata-skip';

// Seeded in local-dev/ldap/base.ldif. LDAP accounts cannot be created through
// the API, so each slot gets its own pre-seeded identity.
const LDAP_ISOLATED_USERS: Record<IsolatedUserSlot, string> = {
  quota: 'quota_ldap',
  'prune-count': 'prune_count_ldap',
  'prune-age': 'prune_age_ldap',
  'prune-both': 'prune_both_ldap',
  'logout-success': 'logout_success_ldap',
  'logout-error': 'logout_error_ldap',
  'logout-access': 'logout_access_ldap',
  'metadata-submit': 'metadata_submit_ldap',
  'metadata-skip': 'metadata_skip_ldap',
};

async function createDatabaseUser(superuserApi: TestApi): Promise<CreatedUser> {
  const created = await superuserApi.user('iso');
  await superuserApi.raw.updateUserAsSuperuser(created.username, {
    email: created.email,
  });
  return created;
}

async function signedInApi(
  request: APIRequestContext,
  user: CreatedUser,
): Promise<TestApi> {
  const client = new ApiClient(request);
  await client.signIn(user.username, user.password);
  client.setCredentials(user.username, user.password);
  return new TestApi(client, user.username);
}

async function setReactUICookie(context: BrowserContext): Promise<void> {
  const domain = new URL(BASE_URL).hostname;
  await context.addCookies([
    {name: 'defaultui', value: 'react', domain, path: '/'},
  ]);
}

// Quay's FRESH_LOGIN_TIMEOUT = "10m" (config.py), hardcoded here since it is
// not exposed by the /config endpoint.
const FRESH_LOGIN_TIMEOUT_MS = 10 * 60 * 1000;
// Tracks the last sign-in of each worker's superuserContext and
// readonlyContext, so their page fixtures only re-sign-in once the session is
// old enough to risk falling outside FRESH_LOGIN_TIMEOUT_MS.
const SUPERUSER_PAGE_REFRESH_INTERVAL_MS = FRESH_LOGIN_TIMEOUT_MS / 2;
const superuserPageLastLogin = new WeakMap<BrowserContext, number>();

/**
 * Login a user via API (Database auth) or OIDC browser flow (Keycloak).
 * Detects the auth type from config and uses the appropriate method.
 * The browser context retains session cookies either way.
 */
async function loginUser(
  context: BrowserContext,
  username: string,
  password: string,
  config?: QuayConfig | null,
): Promise<void> {
  const isOIDC = config?.config?.AUTHENTICATION_TYPE === 'OIDC';

  if (isOIDC) {
    const page = await context.newPage();
    try {
      // Request the provider URL directly. This avoids depending on whether
      // the React sign-in page has rendered before its single-provider
      // auto-redirect runs, and keeps the OAuth session in this context.
      const provider = config?.external_login?.[0];
      if (!provider) {
        throw new Error('No OIDC external login provider is configured');
      }
      const csrfToken = await requestCsrfToken(context.request, BASE_URL);
      const loginResponse = await context.request.post(
        `${BASE_URL}/api/v1/externallogin/${provider.id}`,
        {
          data: {kind: 'login'},
          headers: {'X-CSRF-Token': csrfToken},
        },
      );
      if (!loginResponse.ok()) {
        throw new Error(
          `Could not obtain OIDC login URL: ${loginResponse.status()}`,
        );
      }
      const {auth_url: authUrl} = (await loginResponse.json()) as {
        auth_url: string;
      };
      await page.goto(authUrl);
      await page.waitForURL(/.*realms\/.*/, {timeout: 15000});
      await page.fill('#username', username);
      await page.fill('#password', password);
      await page.click('#kc-login');
      // Wait for redirect back to Quay (exclude Keycloak realm paths)
      await page.waitForURL(
        (url) =>
          url.origin === new URL(BASE_URL).origin &&
          !url.pathname.includes('/realms/'),
        {timeout: 15000},
      );
    } finally {
      await page.close();
    }
  } else {
    const api = new ApiClient(context.request);
    await api.signIn(username, password);
  }
}

/**
 * Extended test fixtures providing authenticated contexts
 */
type TestFixtures = {
  // CSRF token for API calls (after login)
  csrfToken: string;

  // Pre-authenticated page as regular user
  authenticatedPage: Page;

  // Pre-authenticated page as superuser
  superuserPage: Page;

  // Pre-authenticated page as readonly user
  readonlyPage: Page;

  // Fresh unauthenticated page for anonymous user tests
  unauthenticatedPage: Page;

  // Pre-authenticated API request context as regular user
  authenticatedRequest: APIRequestContext;

  // Pre-authenticated API request context as superuser
  superuserRequest: APIRequestContext;

  // Pre-authenticated API request context as readonly user
  readonlyRequest: APIRequestContext;

  // Quay configuration (features, config settings)
  quayConfig: QuayConfig;

  // API client for regular user with auto-cleanup
  api: TestApi;

  // API client for superuser with auto-cleanup
  superuserApi: TestApi;

  // API client for readonly user with auto-cleanup
  readonlyApi: TestApi;

  // RawApiClient authenticated as admin/superuser (no browser required)
  adminClient: RawApiClient;

  // RawApiClient authenticated as normal user (no browser required)
  userClient: RawApiClient;

  // RawApiClient authenticated as the readonly superuser (no browser
  // required). Skips the test when the readonly superuser is not
  // configured or lacks superuser privileges.
  readonlyClient: RawApiClient;

  // Unauthenticated RawApiClient (no browser required)
  anonClient: RawApiClient;

  // Isolated user with its own API client (no shared namespace state)
  freshUser: {user: CreatedUser; api: TestApi};

  // User with its own API client that works under Database and LDAP auth.
  // Database creates (and deletes) a unique user; LDAP signs in the slot's
  // seeded identity, which is never deleted. Not supported under OIDC.
  isolatedUser: (
    slot: IsolatedUserSlot,
  ) => Promise<{user: CreatedUser; api: TestApi}>;

  // Auto-fixture: skips tests based on @feature: tags (runs automatically)
  _autoSkipByFeature: void;

  // Auto-fixture: skips tests based on @auth: tags (runs automatically)
  _autoSkipByAuth: void;

  // Registry image tooling availability (cached per worker)
  containerAvailable: boolean;

  // Auto-fixture: skips tests based on @container tag (runs automatically)
  _autoSkipByContainer: void;

  // Helm CLI availability (cached per worker)
  helmAvailable: boolean;

  // Auto-fixture: skips tests based on @helm tag (runs automatically)
  _autoSkipByHelm: void;

  // WebhookReceiver that auto-starts and auto-stops per test
  webhook: WebhookReceiver;

  // Per-test W3C trace id/span id, propagated as a `traceparent` header on
  // browser contexts and API request contexts
  traceparent: TraceContext;

  // Auto-fixture: attaches Jaeger spans to the test report on failure
  // (runs automatically)
  _autoFailureArtifacts: void;

  // Auto-fixture: every browser/API request context created during the test
  // carries its traceparent (runs automatically)
  _autoTraceparent: void;
};

/**
 * Worker fixtures (shared across tests in same worker)
 */
type WorkerFixtures = {
  // Browser context with regular user auth
  userContext: BrowserContext;

  // Browser context with superuser auth
  superuserContext: BrowserContext;

  // Browser context with readonly user auth
  readonlyContext: BrowserContext;

  // Cached Quay config (fetched once per worker)
  cachedQuayConfig: QuayConfig;

  // Cached registry image tooling availability (checked once per worker)
  cachedContainerAvailable: boolean;

  // Cached Helm CLI availability (checked once per worker)
  cachedHelmAvailable: boolean;
};

/**
 * Extended test with custom fixtures
 */
export const test = base.extend<TestFixtures, WorkerFixtures>({
  // =========================================================================
  // Worker-scoped fixtures (created once per worker)
  // =========================================================================

  // Every browser.newContext() made during a test, the built-in context/page
  // included, carries that test's traceparent (see _autoTraceparent).
  browser: [
    async ({browser}, use) => {
      patchBrowserNewContext(browser);
      await use(browser);
    },
    {scope: 'worker'},
  ],

  userContext: [
    async ({browser, cachedQuayConfig}, use) => {
      const context = await browser.newContext();
      await setReactUICookie(context);
      const users = getTestUsers(cachedQuayConfig);
      await loginUser(
        context,
        users.user.username,
        users.user.password,
        cachedQuayConfig,
      );
      await use(context);
      await context.close();
    },
    {scope: 'worker'},
  ],

  superuserContext: [
    async ({browser, cachedQuayConfig}, use) => {
      const context = await browser.newContext();
      await setReactUICookie(context);
      const users = getTestUsers(cachedQuayConfig);
      await loginUser(
        context,
        users.admin.username,
        users.admin.password,
        cachedQuayConfig,
      );
      superuserPageLastLogin.set(context, Date.now());
      await use(context);
      await context.close();
    },
    {scope: 'worker'},
  ],

  readonlyContext: [
    async ({browser, cachedQuayConfig}, use) => {
      const context = await browser.newContext();
      await setReactUICookie(context);
      const users = getTestUsers(cachedQuayConfig);
      await loginUser(
        context,
        users.readonly.username,
        users.readonly.password,
        cachedQuayConfig,
      );
      superuserPageLastLogin.set(context, Date.now());
      await use(context);
      await context.close();
    },
    {scope: 'worker'},
  ],

  cachedQuayConfig: [
    // eslint-disable-next-line no-empty-pattern
    async ({}, use) => {
      const raw = process.env.QUAY_CONFIG_JSON;
      if (!raw) {
        throw new Error(
          'QUAY_CONFIG_JSON not set -- globalSetup must run before workers',
        );
      }
      await use(JSON.parse(raw) as QuayConfig);
    },
    {scope: 'worker'},
  ],

  cachedContainerAvailable: [
    // eslint-disable-next-line no-empty-pattern
    async ({}, use) => {
      const available = await isContainerRuntimeAvailable();
      await use(available);
    },
    {scope: 'worker'},
  ],

  cachedHelmAvailable: [
    // eslint-disable-next-line no-empty-pattern
    async ({}, use) => {
      const available = await isHelmAvailable();
      await use(available);
    },
    {scope: 'worker'},
  ],

  // =========================================================================
  // Test-scoped fixtures (created fresh for each test)
  // =========================================================================

  // Per-test trace id/span id, minted once and reused by every page/request
  // fixture below so all backend spans for a test share one trace id. The
  // trace id is recorded as a test annotation so it lands in the HTML/JSON
  // report and can be looked up in Jaeger.
  // eslint-disable-next-line no-empty-pattern
  traceparent: async ({}, use, testInfo) => {
    const trace = newTraceContext();
    testInfo.annotations.push({
      type: 'trace-id',
      description: trace.traceId,
    });
    await use(trace);
  },

  csrfToken: async ({userContext}, use) => {
    const api = new ApiClient(userContext.request);
    const token = await api.getToken();
    await use(token);
  },

  authenticatedPage: async ({userContext, traceparent}, use) => {
    const page = await userContext.newPage();
    // page-level headers are test-scoped and override the (worker-scoped,
    // shared) context headers, so this cannot leak into other tests.
    await page.setExtraHTTPHeaders({traceparent: traceparent.traceparent});
    await use(page);
    await page.close();
  },

  superuserPage: async (
    {superuserContext, cachedQuayConfig, traceparent},
    use,
  ) => {
    // superuserContext is worker-scoped and signs in once; a test running
    // near the end of a long worker lifetime can land outside Quay's 10m
    // fresh-login window, so refresh the session before handing out a page.
    // Skip under OIDC: Quay's SSO pass-through means a repeat browser login
    // just times out waiting for a Keycloak redirect that never happens
    // (there is no password-verify modal to refresh on that path anyway).
    // Re-login also rotates the session CSRF token, so an ApiClient that
    // cached a token before this refresh must refetch it before writing.
    const isOIDC = cachedQuayConfig?.config?.AUTHENTICATION_TYPE === 'OIDC';
    const lastLogin = superuserPageLastLogin.get(superuserContext) ?? 0;
    // A test that runs longer than this refresh window can still run the
    // session past FRESH_LOGIN_TIMEOUT_MS mid-test even though it was fresh
    // at start; testInfo.timeout during fixture setup
    // always reads the config default (test.setTimeout() calls in the test
    // body run later), so there is nothing reliable to key an extra guard
    // off here. Tests that run that long re-sign in directly instead (see
    // build-logs.spec.ts's superuserApi.raw.signIn call).
    if (
      !isOIDC &&
      Date.now() - lastLogin > SUPERUSER_PAGE_REFRESH_INTERVAL_MS
    ) {
      const users = getTestUsers(cachedQuayConfig);
      await loginUser(
        superuserContext,
        users.admin.username,
        users.admin.password,
        cachedQuayConfig,
      );
      superuserPageLastLogin.set(superuserContext, Date.now());
    }
    const page = await superuserContext.newPage();
    await page.setExtraHTTPHeaders({traceparent: traceparent.traceparent});
    await use(page);
    await page.close();
  },

  readonlyPage: async (
    {readonlyContext, cachedQuayConfig, traceparent},
    use,
  ) => {
    // Same fresh-login refresh as superuserPage; see its comment.
    const isOIDC = cachedQuayConfig?.config?.AUTHENTICATION_TYPE === 'OIDC';
    const lastLogin = superuserPageLastLogin.get(readonlyContext) ?? 0;
    if (
      !isOIDC &&
      Date.now() - lastLogin > SUPERUSER_PAGE_REFRESH_INTERVAL_MS
    ) {
      const users = getTestUsers(cachedQuayConfig);
      await loginUser(
        readonlyContext,
        users.readonly.username,
        users.readonly.password,
        cachedQuayConfig,
      );
      superuserPageLastLogin.set(readonlyContext, Date.now());
    }
    const page = await readonlyContext.newPage();
    await page.setExtraHTTPHeaders({traceparent: traceparent.traceparent});
    await use(page);
    await page.close();
  },

  unauthenticatedPage: async ({browser, traceparent}, use) => {
    // Create a fresh browser context without any authentication
    const context = await browser.newContext();
    const page = await context.newPage();
    await page.setExtraHTTPHeaders({traceparent: traceparent.traceparent});
    await use(page);
    await page.close();
    await context.close();
  },

  authenticatedRequest: async ({userContext, traceparent}, use) => {
    // userContext is worker-scoped and reused across tests in this worker,
    // but Playwright runs one test at a time per worker, so setting the
    // header here per test does not race with another test's requests.
    // Cleared after use so a raw-context consumer in a later test gets no
    // traceparent instead of this test's.
    await userContext.setExtraHTTPHeaders({
      traceparent: traceparent.traceparent,
    });
    await use(userContext.request);
    await userContext.setExtraHTTPHeaders({});
  },

  superuserRequest: async ({superuserContext, traceparent}, use) => {
    await superuserContext.setExtraHTTPHeaders({
      traceparent: traceparent.traceparent,
    });
    await use(superuserContext.request);
    await superuserContext.setExtraHTTPHeaders({});
  },

  readonlyRequest: async ({readonlyContext}, use) => {
    await use(readonlyContext.request);
  },

  quayConfig: async ({cachedQuayConfig}, use) => {
    await use(cachedQuayConfig);
  },

  api: async ({authenticatedRequest, quayConfig}, use) => {
    const client = new ApiClient(authenticatedRequest);
    const users = getTestUsers(quayConfig);
    client.setCredentials(users.user.username, users.user.password);
    const testApi = new TestApi(client, users.user.username);
    await use(testApi);
    await testApi.cleanup();
  },

  superuserApi: async ({superuserRequest, cachedQuayConfig}, use) => {
    const client = new ApiClient(superuserRequest);
    const users = getTestUsers(cachedQuayConfig);
    client.setCredentials(users.admin.username, users.admin.password);
    const testApi = new TestApi(client, users.user.username);
    await use(testApi);
    await testApi.cleanup();
  },

  readonlyApi: async ({readonlyRequest, cachedQuayConfig}, use) => {
    const client = new ApiClient(readonlyRequest);
    const users = getTestUsers(cachedQuayConfig);
    client.setCredentials(users.readonly.username, users.readonly.password);
    const testApi = new TestApi(client, users.readonly.username);
    await use(testApi);
    await testApi.cleanup();
  },

  freshUser: async ({superuserApi, playwright, traceparent}, use) => {
    const created = await createDatabaseUser(superuserApi);
    const request = await playwright.request.newContext({
      ...(REQUEST_PROXY ? {proxy: REQUEST_PROXY} : {}),
      ignoreHTTPSErrors: true,
      extraHTTPHeaders: {traceparent: traceparent.traceparent},
    });
    const testApi = await signedInApi(request, created);

    await use({user: created, api: testApi});

    await testApi.cleanup();
    await request.dispose();
  },

  isolatedUser: async (
    {superuserApi, playwright, traceparent, cachedQuayConfig},
    use,
  ) => {
    const authType = cachedQuayConfig?.config?.AUTHENTICATION_TYPE;
    const opened: {api: TestApi; request: APIRequestContext}[] = [];

    await use(async (slot) => {
      if (authType === 'OIDC') {
        throw new Error(`isolatedUser('${slot}') is not supported under OIDC`);
      }
      let user: CreatedUser;
      if (authType === 'LDAP') {
        const username = LDAP_ISOLATED_USERS[slot];
        user = {
          username,
          email: `${username}@example.com`,
          password: 'password',
        };
      } else {
        user = await createDatabaseUser(superuserApi);
      }
      const request = await playwright.request.newContext({
        ...(REQUEST_PROXY ? {proxy: REQUEST_PROXY} : {}),
        ignoreHTTPSErrors: true,
        extraHTTPHeaders: {traceparent: traceparent.traceparent},
      });
      // Under LDAP this first sign-in is what creates the Quay account.
      const api = await signedInApi(request, user);
      opened.push({api, request});
      return {user, api};
    });

    let firstError: unknown;
    for (const {api, request} of opened.reverse()) {
      try {
        await api.cleanup();
      } catch (err) {
        firstError ??= err;
      } finally {
        try {
          await request.dispose();
        } catch (err) {
          firstError ??= err;
        }
      }
    }
    if (firstError !== undefined) throw firstError;
  },

  // =========================================================================
  // API-only fixtures (no browser required)
  // =========================================================================

  adminClient: async ({playwright, cachedQuayConfig, traceparent}, use) => {
    const request = await playwright.request.newContext({
      ...(REQUEST_PROXY ? {proxy: REQUEST_PROXY} : {}),
      ignoreHTTPSErrors: true,
      extraHTTPHeaders: {traceparent: traceparent.traceparent},
    });
    try {
      const client = new RawApiClient(request, API_URL);
      const users = getTestUsers(cachedQuayConfig);
      await client.signIn(users.admin.username, users.admin.password);
      await use(client);
    } finally {
      await request.dispose();
    }
  },

  userClient: async ({playwright, cachedQuayConfig, traceparent}, use) => {
    const request = await playwright.request.newContext({
      ...(REQUEST_PROXY ? {proxy: REQUEST_PROXY} : {}),
      ignoreHTTPSErrors: true,
      extraHTTPHeaders: {traceparent: traceparent.traceparent},
    });
    try {
      const client = new RawApiClient(request, API_URL);
      const users = getTestUsers(cachedQuayConfig);
      await client.signIn(users.user.username, users.user.password);
      await use(client);
    } finally {
      await request.dispose();
    }
  },

  // A per-test client (rather than a single beforeAll-built one) so each
  // request carries this test's traceparent; the tradeoff is the superuser
  // privilege GET below re-running once per test instead of once per file.
  readonlyClient: async (
    {playwright, cachedQuayConfig, traceparent},
    use,
    testInfo,
  ) => {
    const request = await playwright.request.newContext({
      ...(REQUEST_PROXY ? {proxy: REQUEST_PROXY} : {}),
      ignoreHTTPSErrors: true,
      extraHTTPHeaders: {traceparent: traceparent.traceparent},
    });
    try {
      const client = new RawApiClient(request, API_URL);
      const users = getTestUsers(cachedQuayConfig);

      try {
        await client.signIn(users.readonly.username, users.readonly.password);
      } catch (err: unknown) {
        // Skip when the readonly user is genuinely not configured (auth
        // rejection), but let infrastructure errors (5xx, network) fail loudly.
        if (
          err instanceof ApiRequestError &&
          (err.status === 401 || err.status === 403)
        ) {
          testInfo.skip(true, 'Readonly superuser is not configured');
        }
        throw err;
      }

      // Verify readonly user actually has superuser privileges
      // (GET /api/v1/superuser/users/ requires superuser access)
      const suCheck = await client.get('/api/v1/superuser/users/');
      if (suCheck.status() === 401 || suCheck.status() === 403) {
        testInfo.skip(true, 'Readonly user does not have superuser privileges');
      }
      if (suCheck.status() !== 200) {
        throw new Error(
          `Unexpected status ${suCheck.status()} verifying readonly superuser privileges`,
        );
      }

      await use(client);
    } finally {
      await request.dispose();
    }
  },

  anonClient: async ({playwright, traceparent}, use) => {
    const request = await playwright.request.newContext({
      ...(REQUEST_PROXY ? {proxy: REQUEST_PROXY} : {}),
      ignoreHTTPSErrors: true,
      extraHTTPHeaders: {traceparent: traceparent.traceparent},
    });
    try {
      const client = new RawApiClient(request, API_URL);
      await use(client);
    } finally {
      await request.dispose();
    }
  },

  // Built-in request context overridden so raw API calls carry the per-test
  // traceparent (needed for server-span collection on failure); contexts a
  // spec creates itself get it from _autoTraceparent. Only
  // forwards baseURL/ignoreHTTPSErrors/traceparent, not other context
  // options (e.g. devices['Desktop Chrome']'s userAgent); harmless while no
  // test.use() overrides contextOptions in this suite.
  request: async ({playwright, baseURL, traceparent}, use) => {
    const request = await playwright.request.newContext({
      baseURL,
      ...(REQUEST_PROXY ? {proxy: REQUEST_PROXY} : {}),
      ignoreHTTPSErrors: true,
      extraHTTPHeaders: {traceparent: traceparent.traceparent},
    });
    try {
      await use(request);
    } finally {
      await request.dispose();
    }
  },

  // =========================================================================
  // Auto-fixture: Skip tests based on @feature: tags
  // =========================================================================

  /**
   * Automatically skip tests that have @feature:X tags when those
   * features are not enabled in Quay config.
   *
   * This eliminates the need for manual `test.skip(...skipUnlessFeature(...))`
   * calls in each test. Just add the tag to the describe block:
   *
   * @example
   * ```typescript
   * test.describe('Repository Mirroring', {tag: ['@feature:REPO_MIRROR']}, () => {
   *   test('creates mirror', async ({authenticatedPage}) => {
   *     // Auto-skipped if REPO_MIRROR is not enabled - no manual skip needed!
   *   });
   * });
   * ```
   */
  _autoSkipByFeature: [
    async ({quayConfig}, use, testInfo) => {
      // Extract feature names from @feature:X tags
      const featureTags = testInfo.tags
        .filter((tag) => tag.startsWith('@feature:'))
        .map((tag) => tag.replace('@feature:', '') as QuayFeature);

      if (featureTags.length > 0) {
        const [shouldSkip, reason] = skipUnlessFeature(
          quayConfig,
          ...featureTags,
        );
        testInfo.skip(shouldSkip, reason);
      }

      await use();
    },
    {auto: true},
  ],

  // =========================================================================
  // Auto-fixture: Skip tests based on @auth: tags
  // =========================================================================

  /**
   * Automatically skip tests that have @auth:X tags when the
   * Quay auth type doesn't match.
   *
   * @example
   * ```typescript
   * test.describe('Password Change', {tag: ['@auth:Database']}, () => {
   *   test('changes password', async ({authenticatedPage}) => {
   *     // Auto-skipped if auth type is not Database!
   *   });
   * });
   * ```
   */
  _autoSkipByAuth: [
    async ({quayConfig}, use, testInfo) => {
      // Extract auth types from @auth:X tags
      const authTags = testInfo.tags
        .filter((tag) => tag.startsWith('@auth:'))
        .map((tag) => tag.replace('@auth:', '') as QuayAuthType);

      if (authTags.length > 0) {
        const [shouldSkip, reason] = skipUnlessAuthType(
          quayConfig,
          ...authTags,
        );
        testInfo.skip(shouldSkip, reason);
      }

      await use();
    },
    {auto: true},
  ],

  // =========================================================================
  // Registry image tooling availability
  // =========================================================================

  containerAvailable: async ({cachedContainerAvailable}, use) => {
    await use(cachedContainerAvailable);
  },

  // =========================================================================
  // Helm CLI availability
  // =========================================================================

  helmAvailable: async ({cachedHelmAvailable}, use) => {
    await use(cachedHelmAvailable);
  },

  // =========================================================================
  // Auto-fixture: Skip tests based on @container tag
  // =========================================================================

  /**
   * Automatically skip tests that have @container tag when registry
   * image tooling (skopeo) is not available.
   *
   * @example
   * ```typescript
   * test.describe('Push Tests', {tag: ['@container']}, () => {
   *   test('pushes image', async ({authenticatedPage}) => {
   *     // Auto-skipped if registry image tooling is unavailable!
   *   });
   * });
   * ```
   */
  _autoSkipByContainer: [
    async ({containerAvailable}, use, testInfo) => {
      const hasContainerTag = testInfo.tags.includes('@container');
      if (hasContainerTag && !containerAvailable) {
        testInfo.skip(true, 'Registry image tooling (skopeo) required');
      }
      await use();
    },
    {auto: true},
  ],

  // =========================================================================
  // Auto-fixture: Skip tests based on @helm tag
  // =========================================================================

  /**
   * Automatically skip tests that have @helm tag when the
   * Helm CLI is not available.
   *
   * @example
   * ```typescript
   * test.describe('Helm Chart Tests', {tag: ['@helm']}, () => {
   *   test('pushes chart', async ({authenticatedPage}) => {
   *     // Auto-skipped if Helm CLI not available!
   *   });
   * });
   * ```
   */
  _autoSkipByHelm: [
    async ({helmAvailable}, use, testInfo) => {
      const hasHelmTag = testInfo.tags.includes('@helm');
      if (hasHelmTag && !helmAvailable) {
        testInfo.skip(true, 'Helm CLI required');
      }
      await use();
    },
    {auto: true},
  ],

  // eslint-disable-next-line no-empty-pattern
  webhook: async ({}, use) => {
    const receiver = new WebhookReceiver();
    await receiver.start();
    await use(receiver);
    await receiver.stop();
  },

  // =========================================================================
  // Auto-fixture: attach failure diagnostics
  // =========================================================================

  /**
   * On test failure, best-effort attach Jaeger spans for this test's trace
   * id. Never throws -- a failed attachment must not mask the original
   * test failure or fail an otherwise-passing test.
   */
  _autoFailureArtifacts: [
    async ({traceparent}, use, testInfo) => {
      await use();
      if (shouldCollect(testInfo.status, testInfo.expectedStatus)) {
        // attachFailureArtifacts never throws -- it handles its own
        // best-effort diagnostics internally.
        await attachFailureArtifacts(testInfo, traceparent);
      }
    },
    {auto: true},
  ],

  /**
   * Adds this test's traceparent to every browser.newContext() (through the
   * worker-scoped browser override) and playwright.request.newContext() call
   * made while it runs, including the built-in context/page fixtures, so
   * specs need not pass the header. Depends on no browser, so API-only tests
   * launch none. Not active in beforeAll/afterAll, where no test trace exists.
   */
  _autoTraceparent: [
    async ({playwright, traceparent}, use) => {
      const restore = installTraceparentPatch(
        playwright.request,
        traceparent.traceparent,
      );
      try {
        await use();
      } finally {
        await restore();
      }
    },
    {auto: true},
  ],
});

// Re-export expect for convenience
export {expect};

export {uniqueName} from './utils/test-utils';

// ============================================================================
// Mailpit: Re-export from utils for backward compatibility
// ============================================================================

export {mailpit} from './utils/mailpit';
export type {MailpitMessage, MailpitMessagesResponse} from './utils/mailpit';

// ============================================================================
// Webhook: Re-export from utils
// ============================================================================

export {WebhookReceiver} from './utils/webhook';
export type {WebhookRequest} from './utils/webhook';
