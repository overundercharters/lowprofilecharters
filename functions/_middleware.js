// www -> bare domain (one site for Google), and keep the *.pages.dev preview out of search.
export async function onRequest({ request, next }) {
  const url = new URL(request.url);
  if (url.hostname === "www.lowprofilecharters.com") {
    url.hostname = "lowprofilecharters.com";
    return Response.redirect(url.toString(), 301);
  }
  const res = await next();
  if (url.hostname.endsWith(".pages.dev")) {
    const r = new Response(res.body, res);
    r.headers.set("X-Robots-Tag", "noindex");
    return r;
  }
  return res;
}
