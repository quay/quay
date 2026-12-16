from unittest.mock import MagicMock

import fakeredis

from data.billing import FakeStripe
from endpoints.api.subscribe import subscription_view


def _make_subscription(plan_id="bus-medium-2018", status="active", used_repos=3):
    sub = MagicMock()
    sub.plan.id = plan_id
    sub.status = status
    sub.current_period_start = 1700000000
    sub.current_period_end = 1702592000
    sub.trial_start = None
    sub.trial_end = None
    return sub


def test_subscription_view_includes_status():
    sub = _make_subscription(status="active")
    view = subscription_view(sub, 3)
    assert "status" in view, "subscription_view must return a 'status' field"
    assert view["status"] == "active"


def test_subscription_view_past_due_status():
    sub = _make_subscription(status="past_due")
    view = subscription_view(sub, 5)
    assert view["status"] == "past_due"


def test_subscription_view_trialing_status():
    sub = _make_subscription(status="trialing")
    view = subscription_view(sub, 0)
    assert view["status"] == "trialing"


def test_subscription_view_with_real_fake_stripe_subscription(monkeypatch):
    # MagicMock auto-creates attributes, so exercise the real FakeStripe object
    # that local-dev billing hands to the serializer.
    monkeypatch.setattr(FakeStripe, "redis", fakeredis.FakeStrictRedis())
    monkeypatch.setattr(FakeStripe, "ACTIVE_CUSTOMERS", {})
    customer = FakeStripe.Customer.create()
    FakeStripe.Customer.modify(customer.id, plan="bus-micro-2018")
    subscription = FakeStripe.Customer.retrieve(customer.id).subscription

    view = subscription_view(subscription, 2)

    assert view["status"] == "active"
    assert view["plan"] == "bus-micro-2018"
    assert view["usedPrivateRepos"] == 2
