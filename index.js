const BASE_URL = "https://zutonline.com";

export async function sanitize(content) {
  const res = await fetch(`${BASE_URL}/api/public/sanitize`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ content })
  });
  if (!res.ok) throw new Error(`ZUT Sanitize failed: ${res.status}`);
  return res.json();
}

export async function verify(target, type = "npm_package") {
  const url = new URL(`${BASE_URL}/api/public/verify`);
  url.searchParams.set("target", target);
  url.searchParams.set("type", type);
  const res = await fetch(url);
  if (!res.ok) throw new Error(`ZUT Verify failed: ${res.status}`);
  return res.json();
}
