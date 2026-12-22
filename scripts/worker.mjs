const privateHeaders = {
  "Cache-Control": "private, no-store",
  "Referrer-Policy": "no-referrer",
  "X-Robots-Tag": "noindex, nofollow",
  "X-Content-Type-Options": "nosniff",
};

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.protocol !== "https:") {
      url.protocol = "https:";
      return Response.redirect(url, 308);
    }

    const auth = request.headers.get("Authorization") || "";
    const expected = "Basic " + btoa("docs:" + env.DOCS_PASSWORD);
    const bytes = new TextEncoder();
    if (!env.DOCS_PASSWORD || auth.length !== expected.length ||
        bytes.encode(auth).length !== expected.length ||
        !crypto.subtle.timingSafeEqual(bytes.encode(auth), bytes.encode(expected))) {
      return new Response("Authentication required", {
        status: 401,
        headers: { ...privateHeaders, "WWW-Authenticate": 'Basic realm="oneZero Docs"' },
      });
    }

    if (url.pathname === "/") url.pathname = "/index.html";
    const asset = await env.ASSETS.fetch(new Request(url, request));
    const response = new Response(asset.body, asset);
    for (const [name, value] of Object.entries(privateHeaders)) response.headers.set(name, value);
    return response;
  },
};
