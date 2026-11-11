import { z } from "zod";

/** Shared Zod schemas — used on both client (react-hook-form) and server. */

export const signupSchema = z.object({
  name: z.string().min(2, "Name is too short").max(100),
  email: z.string().email("Enter a valid email"),
  password: z
    .string()
    .min(8, "At least 8 characters")
    .regex(/[a-zA-Z]/, "Must include a letter")
    .regex(/[0-9]/, "Must include a number"),
  role: z.enum(["STUDENT", "TEACHER", "INSTITUTION_ADMIN"]).default("STUDENT"),
  institutionName: z.string().max(200).optional(),
  institutionCode: z.string().max(20).optional(),
  acceptTerms: z.literal(true, { errorMap: () => ({ message: "You need to accept the Terms and Privacy Policy" }) }),
  ageConfirmed: z.literal(true, { errorMap: () => ({ message: "Please confirm your age" }) }),
  twoFactor: z.boolean().optional(),
  school: z.string().max(200).optional(),
  schoolCountry: z.string().max(100).nullable().optional(),
});

export const loginSchema = z.object({
  email: z.string().email(),
  password: z.string().min(1),
});

export const onboardingSchema = z.object({
  mypYear: z.number().int().min(1).max(5),
  subjectIds: z.array(z.string()).min(1).max(6),
  targetGrades: z.record(z.string(), z.number().int().min(1).max(7)),
  examDate: z.string().datetime().optional(),
});

export const classroomSchema = z.object({
  name: z.string().min(2).max(100),
  subjectId: z.string().optional(),
  yearGroup: z.number().int().min(1).max(5).optional(),
});

export const assignmentSchema = z.object({
  type: z.enum(["HOMEWORK", "CLASSWORK", "TEST", "VIDEO", "RESOURCE"]),
  title: z.string().min(2).max(200),
  instructions: z.string().max(5000).optional(),
  dueDate: z.string().datetime().optional(),
  points: z.number().int().min(0).max(1000).optional(),
  contentRef: z
    .object({
      kind: z.enum(["lesson", "question", "pastPaper", "deck", "book"]),
      id: z.string(),
    })
    .optional(),
  rubric: z
    .array(z.object({ criterion: z.string(), maxPoints: z.number().int().min(1), description: z.string().optional() }))
    .optional(),
});

export const attendanceSchema = z.object({
  date: z.string().regex(/^\d{4}-\d{2}-\d{2}$/, "Date must be yyyy-mm-dd").refine((d) => !Number.isNaN(new Date(d).getTime()), "Invalid date"),
  records: z.array(
    z.object({
      studentId: z.string(),
      status: z.enum(["PRESENT", "ABSENT", "LATE", "EXCUSED"]),
    })
  ),
});

export const gradeSchema = z.object({
  grade: z.number().min(0).optional(),
  feedback: z.string().max(5000).optional(),
  rubricScores: z.array(z.object({ criterion: z.string(), points: z.number().min(0) })).optional(),
});

export const consultancySchema = z.object({
  category: z.string().min(2).max(100),
  subject: z.string().max(100).optional(),
  message: z.string().min(10).max(5000),
});

export const chatSchema = z.object({
  message: z.string().min(1).max(8000),
});

// Mock-exam result webhook payload (from external eAssessment simulator).
export const mockExamResultSchema = z.object({
  studentId: z.string(),
  subjectId: z.string().optional(),
  score: z.number().min(0),
  maxScore: z.number().positive(),
  breakdown: z
    .array(
      z.object({
        topicId: z.string(),
        topicName: z.string().optional(),
        score: z.number().min(0),
        maxScore: z.number().positive(),
      })
    )
    .default([]),
  completedAt: z.string().datetime(),
  externalSessionId: z.string(),
});

/** Parse a request body against a schema; throws 400 Response with details. */
export async function parseBody<S extends z.ZodTypeAny>(req: Request, schema: S): Promise<z.infer<S>> {
  let json: unknown;
  try {
    json = await req.json();
  } catch {
    throw Response.json({ error: "Invalid JSON body" }, { status: 400 });
  }
  const result = schema.safeParse(json);
  if (!result.success) {
    throw Response.json(
      { error: "Validation failed", details: result.error.flatten() },
      { status: 400 }
    );
  }
  return result.data;
}

/**
 * Wrap a route handler so `throw Response.json(...)` works as control flow
 * and unexpected errors become clean 500s.
 */
export function handler<Args extends unknown[]>(
  fn: (...args: Args) => Promise<Response>
): (...args: Args) => Promise<Response> {
  return async (...args: Args) => {
    try {
      return await fn(...args);
    } catch (err) {
      if (err instanceof Response) return err;
      console.error("[api]", err);
      return Response.json({ error: "Internal server error" }, { status: 500 });
    }
  };
}
