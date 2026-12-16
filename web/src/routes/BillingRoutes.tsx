import {useParams} from 'react-router-dom';
import Alerts from './Alerts';
import {NavigationPath} from './NavigationPath';
import {InvoiceList} from './OrganizationsList/Organization/Tabs/Settings/InvoiceList';
import {SubscriptionList} from './OrganizationsList/Organization/Tabs/Settings/SubscriptionList';
import {ChangePlan} from './OrganizationsList/Organization/Tabs/Settings/ChangePlan';

function InvoiceListRoute() {
  const {organizationName} = useParams<{organizationName: string}>();
  return <InvoiceList organizationName={organizationName} />;
}

function SubscriptionListRoute() {
  const {organizationName} = useParams<{organizationName: string}>();
  return <SubscriptionList organizationName={organizationName} />;
}

function ChangePlanRoute() {
  const {organizationName} = useParams<{organizationName: string}>();
  return <ChangePlan organizationName={organizationName} />;
}

/**
 * Console-plugin subscriptions page. OrgSubscriptionModal reports success
 * through the shared UI alert state, but unlike StandaloneMain the plugin shell
 * renders no global <Alerts />, so the confirmation would never be shown.
 *
 * Render exactly one here, scoped to this page (the standalone shell already
 * renders a global one, and pages such as Plan information render their own, so
 * a shell-level renderer would show every alert twice). Stale alerts are
 * dropped by the plugin shell on every route change (ClearAlertsOnNavigation in
 * PluginMain), which also covers moving between organizations on this route and
 * alerts that settle after the user has left.
 */
function PluginSubscriptionListRoute() {
  return (
    <>
      <Alerts />
      <SubscriptionListRoute />
    </>
  );
}

const invoiceListRoute = {
  path: NavigationPath.invoiceList,
  Component: <InvoiceListRoute />,
};

const changePlanRoute = {
  path: NavigationPath.organizationPlans,
  Component: <ChangePlanRoute />,
};

/**
 * Billing destinations linked from Plan information (Change Plan, View
 * invoices, View subscriptions) for the standalone app, whose shell renders
 * alerts globally.
 */
export const billingRoutes = [
  {
    path: NavigationPath.subscriptionList,
    Component: <SubscriptionListRoute />,
  },
  invoiceListRoute,
  changePlanRoute,
];

/** The same destinations for the console plugin, which has no global alerts. */
export const pluginBillingRoutes = [
  {
    path: NavigationPath.subscriptionList,
    Component: <PluginSubscriptionListRoute />,
  },
  invoiceListRoute,
  changePlanRoute,
];
