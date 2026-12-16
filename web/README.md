# Quay UI

UI for Quay based on React and Patternfly framework

## Installation

It is assumed that you have a Quay instance running that you can point the UI to.
Run the following commands to get started

```bash
git clone https://github.com/quay/quay-ui.git
cd quay-ui
npm install
```

## Development

Start the dev server by running

```bash
npm start
```

Runs the app in the development mode.\
Open [http://localhost:9000](http://localhost:9000) to view it in the browser.

The page will reload if you make edits.\
You will also see any lint errors in the console.

By default the UI connects to the quay backend for API. If you don't have
a backend or want to develop without a backend you can set the environment
variable `MOCK_API=true` before running `npm start`.

In order for you to use this with a Quay backend, you need to configure CORS on the Quay side.
Add the following to your `config.yaml` in Quay

```yaml
CORS_ORIGIN: "http://localhost:9000"
```

If you are using `docker-compose` for local development, you can add this to `local-dev/stack/config.yaml`
in the Quay repo.

## Testing

```bash
npm test
```

Launches the test runner in the interactive watch mode.\
See the section about [running tests](https://facebook.github.io/create-react-app/docs/running-tests) for more information.

### E2E Tests

E2E tests use [Playwright](https://playwright.dev/). See `web/playwright/` for tests and configuration.

To run tests locally:
- Start the application with `pnpm start`
- Run the tests with `pnpm run test:e2e`

For the OIDC login audit test, set `PLAYWRIGHT_ACTION_LOG_AUDIT_LOGINS` to match
the deployment's `ACTION_LOG_AUDIT_LOGINS` setting. It accepts `true` or `false`;
unset defaults to `true`, as Quay does. Set it to `false` only when the
deployment disables login auditing: the audit test is reported as skipped, and
the OIDC login identity test still runs. The test cannot read this setting from
`/config`.

#### Failure artifacts

On a failed test attempt, in addition to the Playwright trace/screenshot/video,
the test report gets one more attachment: `server-spans.json` (backend spans
for the test from Jaeger). Every test also carries a `trace-id` annotation
(visible in the HTML report and the JSON report's test annotations) — look it
up directly in Jaeger's trace search.

Span collection degrades gracefully instead of failing the test: if
`JAEGER_QUERY_URL` is unset or unreachable, the trace is empty, or the reply
is malformed, the reason is recorded as a line in `not-collected.txt` instead
of the span attachment. This never fails a test and adds at most ~14s, only
on failure.

Env var (optional):
- `JAEGER_QUERY_URL` — must be set for Jaeger span collection; unset skips it
  gracefully

No redaction is applied: CI stacks are throwaway and torn down before the
report is published.

## Building for Production

```bash
npm run build
```

Builds the app for production to the `dist` folder.\
It correctly bundles React in production mode and optimizes the build for the best performance.

The build is minified and the filenames include the hashes.
See the section about [deployment](https://facebook.github.io/create-react-app/docs/deployment) for more information.
