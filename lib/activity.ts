import type { Prisma } from "@prisma/client";
import { prisma } from "@/lib/prisma";

/** Record an analytics event (fire-and-forget safe). */
export async function trackEvent(userId: string, type: string, payload: Record<string, unknown> = {}) {
  try {
    await prisma.activityEvent.create({
      data: { userId, type, payload: payload as Prisma.InputJsonValue },
    });
  } catch (err) {
    console.error("[activity]", err);
  }
}

/** Create an in-app notification. */
export async function notify(userId: string, title: string, body?: string, href?: string) {
  try {
    await prisma.notification.create({ data: { userId, title, body, href } });
  } catch (err) {
    console.error("[notify]", err);
  }
}

/** Update the student's study streak based on activity today vs yesterday. */
export async function touchStreak(userId: string) {
  const profile = await prisma.studentProfile.findUnique({ where: { userId } });
  if (!profile) return;
  const now = new Date();
  const last = profile.lastActiveAt;
  let streakDays = profile.streakDays;
  if (!last) {
    streakDays = 1;
  } else {
    const dayMs = 86_400_000;
    const lastDay = Math.floor(last.getTime() / dayMs);
    const today = Math.floor(now.getTime() / dayMs);
    if (today === lastDay + 1) streakDays += 1;
    else if (today > lastDay + 1) streakDays = 1;
  }
  await prisma.studentProfile.update({
    where: { userId },
    data: { streakDays, lastActiveAt: now },
  });
}
