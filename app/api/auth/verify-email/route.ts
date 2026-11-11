import { prisma } from "@/lib/prisma";
import { handler } from "@/lib/validation";
import { NextResponse } from "next/server";

export const GET = handler(async (req: Request) => {
  const url = new URL(req.url);
  const token = url.searchParams.get("token");
  const email = url.searchParams.get("email");
  if (!token || !email) {
    return Response.json({ error: "Missing token or email" }, { status: 400 });
  }

  const record = await prisma.verificationToken.findUnique({ where: { token } });
  if (!record || record.identifier !== email || record.expires < new Date()) {
    return NextResponse.redirect(new URL("/login?verified=invalid", req.url));
  }

  await prisma.$transaction([
    prisma.user.update({ where: { email }, data: { emailVerified: new Date() } }),
    prisma.verificationToken.delete({ where: { token } }),
  ]);

  return NextResponse.redirect(new URL("/login?verified=1", req.url));
});
