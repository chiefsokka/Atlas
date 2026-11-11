import type { Role, SubscriptionStatus } from "@prisma/client";
import type { DefaultSession } from "next-auth";

declare module "next-auth" {
  interface Session {
    user: {
      id: string;
      role: Role;
      subscriptionStatus: SubscriptionStatus;
      trialEndsAt: string | null;
      mustChangePassword: boolean;
      institutionId: string | null;
      /** true for a teacher account an admin has not approved yet */
      teacherPending: boolean;
      /** session version and device id, checked against the database on every API call */
      tv: number;
      did?: string;
    } & DefaultSession["user"];
  }
}

declare module "next-auth/jwt" {
  interface JWT {
    role?: Role;
    subscriptionStatus?: SubscriptionStatus;
    trialEndsAt?: string | null;
    mustChangePassword?: boolean;
    institutionId?: string | null;
    teacherPending?: boolean;
    package?: "FREE" | "PREMIUM" | "PRO";
    did?: string;
    chk?: number;
    revoked?: boolean;
    tv?: number;
  }
}
