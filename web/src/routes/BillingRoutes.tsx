import {useParams} from 'react-router-dom';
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
 * Billing destinations linked from Plan information (Change Plan, View
 * invoices, View subscriptions). Shared by the standalone app and the console
 * plugin so both register the same routes.
 */
export const billingRoutes = [
  {
    path: NavigationPath.subscriptionList,
    Component: <SubscriptionListRoute />,
  },
  {
    path: NavigationPath.invoiceList,
    Component: <InvoiceListRoute />,
  },
  {
    path: NavigationPath.organizationPlans,
    Component: <ChangePlanRoute />,
  },
];
