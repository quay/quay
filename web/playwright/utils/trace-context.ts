import type {APIRequest, Browser, BrowserContext} from '@playwright/test';

type Headers = {[key: string]: string};

/**
 * Returns newContext options carrying `traceparent`, unless the caller
 * already set one (any header-name case).
 */
export function withTraceparent<O extends {extraHTTPHeaders?: Headers}>(
  options: O | undefined,
  traceparent: string,
): O {
  const headers = options?.extraHTTPHeaders ?? {};
  if (Object.keys(headers).some((n) => n.toLowerCase() === 'traceparent')) {
    return options as O;
  }
  return {...options, extraHTTPHeaders: {...headers, traceparent}} as O;
}

// The test running in this worker process, set by installTraceparentPatch.
let active:
  | {traceparent: string; open: Map<BrowserContext, Headers>}
  | undefined;

/**
 * Makes browser.newContext add the running test's traceparent while an
 * installTraceparentPatch is in effect, and pass options through otherwise.
 * Kept apart from installTraceparentPatch so tests that never use a browser
 * do not launch one.
 */
export function patchBrowserNewContext(
  browser: Pick<Browser, 'newContext'>,
): void {
  const browserNewContext = browser.newContext;
  browser.newContext = async (options) => {
    const test = active;
    if (!test) {
      return browserNewContext.call(browser, options);
    }
    const context = await browserNewContext.call(
      browser,
      withTraceparent(options, test.traceparent),
    );
    test.open.set(context, options?.extraHTTPHeaders ?? {});
    context.once('close', () => test.open.delete(context));
    return context;
  };
}

/**
 * Makes request.newContext, and a browser.newContext patched by
 * patchBrowserNewContext, add `traceparent` until the returned restore
 * function runs. A browser context created meanwhile and still open at
 * restore (a worker-scoped fixture first set up inside this test) gets back
 * its caller's headers, so later tests in the worker do not inherit this
 * test's trace id.
 */
export function installTraceparentPatch(
  request: Pick<APIRequest, 'newContext'>,
  traceparent: string,
): () => Promise<void> {
  const requestNewContext = request.newContext;
  const test = {traceparent, open: new Map<BrowserContext, Headers>()};
  active = test;
  request.newContext = (options) =>
    requestNewContext.call(request, withTraceparent(options, traceparent));

  return async () => {
    active = undefined;
    request.newContext = requestNewContext;
    await Promise.all(
      Array.from(test.open, ([context, headers]) =>
        context.setExtraHTTPHeaders(headers),
      ),
    );
  };
}
