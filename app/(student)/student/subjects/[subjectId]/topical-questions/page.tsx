import { redirect } from "next/navigation";

/** Merged into the main Question bank, pre-filtered to this subject. */
export default function TopicalQuestionsRedirect({ params }: { params: { subjectId: string } }) {
  redirect(`/student/question-bank?subject=${encodeURIComponent(params.subjectId)}`);
}
