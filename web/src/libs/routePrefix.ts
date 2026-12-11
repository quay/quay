/**
 * Returns the path prefix that precedes Quay's own routes.
 *
 * When Quay is hosted below a console route, e.g.
 * https://stage.foo.redhat.com:1337/settings/quay/organization, the pathname is
 * `/settings/quay/organization` and this returns `/settings/quay`. When Quay is
 * served from the root there is no prefix and the result is empty.
 */
export function getRoutePrefix(pathname: string): string {
  return pathname.replace(
    /\/(overview|organization|organizations|repository|signin)(?=\/|$).*/,
    '',
  );
}
