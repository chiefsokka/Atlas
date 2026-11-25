import { ImageResponse } from "next/og";

/**
 * Link-preview card (Open Graph / Twitter): a capture of the landing-page hero, the brass compass on its pedestal with the
 * headline. The picture lives in app/og-compass.jpg (1200x630); replace that file to change the thumbnail.
 */
export async function renderOg() {
  const data = await fetch(new URL("../app/og-compass.jpg", import.meta.url)).then((r) => r.arrayBuffer());
  return new ImageResponse(
    (
      // eslint-disable-next-line @next/next/no-img-element
      <img src={data as unknown as string} width={1200} height={630} alt="" style={{ width: 1200, height: 630 }} />
    ),
    { width: 1200, height: 630 }
  );
}
