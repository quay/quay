import * as http from 'node:http';
import type {AddressInfo} from 'node:net';
import {test, expect} from '../fixtures';

test.describe('traceparent propagation', {tag: ['@tracing']}, () => {
  test('every context a test creates sends its traceparent', async ({
    page,
    browser,
    playwright,
    traceparent,
  }) => {
    const seen: {[path: string]: string | string[] | undefined} = {};
    const server = http.createServer((req, res) => {
      seen[req.url ?? ''] = req.headers.traceparent;
      res.end('ok');
    });
    await new Promise<void>((resolve) =>
      server.listen(0, '127.0.0.1', resolve),
    );
    const base = `http://127.0.0.1:${(server.address() as AddressInfo).port}`;

    try {
      // The server is on loopback; skip the config's use.proxy, which
      // API request contexts would otherwise inherit.
      const request = await playwright.request.newContext({proxy: undefined});
      await request.get(`${base}/request`);
      await request.dispose();

      const context = await browser.newContext();
      await (await context.newPage()).goto(`${base}/browser`);
      await context.close();

      await page.goto(`${base}/page`);
    } finally {
      server.closeAllConnections();
      await new Promise((resolve) => server.close(resolve));
    }

    expect(seen).toMatchObject({
      '/request': traceparent.traceparent,
      '/browser': traceparent.traceparent,
      '/page': traceparent.traceparent,
    });
  });
});
