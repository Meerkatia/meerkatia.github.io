// Sample only: pushes the daily revenue to Stripe from the browser. Guardmeerkat flags it.
const key = import.meta.env.VITE_STRIPE_SECRET_KEY;

export async function pushRevenue(revenue) {
  await fetch("https://api.stripe.com/v1/billing/meter_events", {
    method: "POST",
    headers: { Authorization: `Bearer ${key}` },
    body: new URLSearchParams({ event_name: "daily_revenue", "payload[value]": revenue }),
  });
}
