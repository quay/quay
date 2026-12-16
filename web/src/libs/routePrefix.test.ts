import {getRoutePrefix} from './routePrefix';

describe('getRoutePrefix', () => {
  it('is empty when Quay is served from the root', () => {
    expect(getRoutePrefix('/organization/my-org')).toBe('');
    expect(getRoutePrefix('/organizations/new')).toBe('');
    expect(getRoutePrefix('/repository/my-org/my-repo')).toBe('');
    expect(getRoutePrefix('/overview')).toBe('');
  });

  it('returns the console prefix that precedes the Quay route', () => {
    expect(getRoutePrefix('/settings/quay/organization/my-org/plans')).toBe(
      '/settings/quay',
    );
    expect(getRoutePrefix('/settings/quay/organizations/new')).toBe(
      '/settings/quay',
    );
    expect(getRoutePrefix('/settings/quay/repository/my-org/repo')).toBe(
      '/settings/quay',
    );
    expect(getRoutePrefix('/settings/quay/overview')).toBe('/settings/quay');
    expect(getRoutePrefix('/settings/quay/signin')).toBe('/settings/quay');
  });

  it('does not treat a longer segment as a Quay route', () => {
    expect(getRoutePrefix('/settings/organization-tools')).toBe(
      '/settings/organization-tools',
    );
  });
});
