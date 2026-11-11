import { redirect } from "next/navigation";

/** Past papers were replaced by video solutions. */
export default function PastPapersRedirect({ params }: { params: { subjectId: string } }) {
  redirect(`/student/videos?subject=${params.subjectId}`);
}
