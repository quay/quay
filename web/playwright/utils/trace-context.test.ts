// @vitest-environment node

import {EventEmitter} from 'events';
import {describe, expect, it, vi} from 'vitest';
import type {APIRequest, Browser} from '@playwright/test';
import {
  installTraceparentPatch,
  patchBrowserNewContext,
  withTraceparent,
} from './trace-context';

const TP = '00-0123456789abcdef0123456789abcdef-0123456789abcdef-01';

describe('withTraceparent', () => {
  it('adds the header when no options are given', () => {
    expect(withTraceparent(undefined, TP)).toEqual({
      extraHTTPHeaders: {traceparent: TP},
    });
  });

  it('keeps other options and headers', () => {
    const options = {
      ignoreHTTPSErrors: true,
      extraHTTPHeaders: {'X-Requested-With': 'XMLHttpRequest'},
    };
    expect(withTraceparent(options, TP)).toEqual({
      ignoreHTTPSErrors: true,
      extraHTTPHeaders: {'X-Requested-With': 'XMLHttpRequest', traceparent: TP},
    });
    expect(options.extraHTTPHeaders).not.toHaveProperty('traceparent');
  });

  it('keeps an explicit traceparent in any case', () => {
    const options = {extraHTTPHeaders: {TraceParent: 'explicit'}};
    expect(withTraceparent(options, TP)).toBe(options);
  });
});

function fakeContext() {
  return Object.assign(new EventEmitter(), {
    setExtraHTTPHeaders: vi.fn().mockResolvedValue(undefined),
  });
}

function fakes() {
  type NewContext<C> = (options?: object) => Promise<C>;
  const browser = {
    newContext: vi.fn<NewContext<ReturnType<typeof fakeContext>>>(async () =>
      fakeContext(),
    ),
  };
  const request = {newContext: vi.fn<NewContext<object>>(async () => ({}))};
  const originals = {
    browser: browser.newContext,
    request: request.newContext,
  };
  patchBrowserNewContext(browser as unknown as Pick<Browser, 'newContext'>);
  const restore = installTraceparentPatch(
    request as unknown as Pick<APIRequest, 'newContext'>,
    TP,
  );
  return {browser, request, originals, restore};
}

describe('installTraceparentPatch', () => {
  it('adds the traceparent to both factories', async () => {
    const {browser, request, originals} = fakes();
    await browser.newContext();
    await request.newContext({ignoreHTTPSErrors: true});
    expect(originals.browser).toHaveBeenCalledWith({
      extraHTTPHeaders: {traceparent: TP},
    });
    expect(originals.request).toHaveBeenCalledWith({
      ignoreHTTPSErrors: true,
      extraHTTPHeaders: {traceparent: TP},
    });
  });

  it('stops adding the traceparent after restore', async () => {
    const {browser, request, originals, restore} = fakes();
    await restore();
    expect(request.newContext).toBe(originals.request);
    await browser.newContext({extraHTTPHeaders: {a: 'b'}});
    expect(originals.browser).toHaveBeenCalledWith({
      extraHTTPHeaders: {a: 'b'},
    });
  });

  it('resets still-open contexts to their own headers, skipping closed ones', async () => {
    const {browser, restore} = fakes();
    const kept = await browser.newContext({extraHTTPHeaders: {a: 'b'}});
    const plain = await browser.newContext();
    const closed = await browser.newContext();
    closed.emit('close');
    await restore();
    expect(kept.setExtraHTTPHeaders).toHaveBeenCalledWith({a: 'b'});
    expect(plain.setExtraHTTPHeaders).toHaveBeenCalledWith({});
    expect(closed.setExtraHTTPHeaders).not.toHaveBeenCalled();
  });
});
