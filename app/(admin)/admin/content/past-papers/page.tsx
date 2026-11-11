import { redirect } from "next/navigation";

/** Past papers were replaced by teacher-solved videos (copyright). */
export default function PastPapersAdminPage() {
  redirect("/admin/content/videos");
}
