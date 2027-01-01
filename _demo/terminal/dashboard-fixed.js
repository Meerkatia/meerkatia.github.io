// The key stays on the server. The browser sends only the number.
export async function pushRevenue(revenue) {
  await fetch("/api/revenue", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ revenue }),
  });
}
