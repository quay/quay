import {useEffect} from 'react';
import {useParams} from 'react-router-dom';
import {useUI} from 'src/contexts/UIContext';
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
 * a shell-level renderer would show every alert twice). Alerts are cleared when
 * leaving, because the plugin does not clear them on navigation and a stale
 * confirmation would otherwise reappear on those other pages.
 */
function PluginSubscriptionListRoute() {
  const {clearAllAlerts} = useUI();
  useEffect(() => clearAllAlerts, [clearAllAlerts]);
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
