// Adds the Personal Project and e-portfolio exemplars in private/exemplars (served only through /api/exemplars/file). Idempotent (keyed by fileUrl).
import { PrismaClient } from "@prisma/client";
const prisma = new PrismaClient();
const PP = "Personal Project";
const rows = [
  ["pp-six-faces-of-bangladesh-grade-6", "Personal Project: The Six Faces of Bangladesh", "PERSONAL_PROJECT", PP, 6, "A Grade 6 Personal Project: a six-part mixed-media art series on Bangladesh's six seasons, with a clear learning goal, process journal and reflection."],
  ["pp-solar-power-bank-grade-6", "Personal Project: Solar Power Bank", "PERSONAL_PROJECT", PP, 6, "A Grade 6 Personal Project that engineers a solar power bank from recycled 18650 cells, with strong research, testing and evaluation."],
  ["pp-calisthenics-website-grade-6", "Personal Project: Calisthenics website for underweight teens", "PERSONAL_PROJECT", PP, 6, "A Grade 6 Personal Project that builds a website guide to calisthenics and nutrition, showing planning, action and reflection."],
  ["pp-passion-journal-grade-6", "Personal Project: Passion Journal", "PERSONAL_PROJECT", PP, 6, "A Grade 6 Personal Project that designs a self-discovery journal for teenagers, with a personal-interest learning goal."],
  ["pp-sensitive-skin-soap-grade-5", "Personal Project: Sensitive-skin soap", "PERSONAL_PROJECT", PP, 5, "A Grade 5 Personal Project making a sustainable, allergen-free bar soap through saponification."],
  ["pp-depression-101-grade-5", "Personal Project: Depression 101", "PERSONAL_PROJECT", PP, 5, "A Grade 5 Personal Project explaining causes of depression and coping strategies for teenagers."],
  ["eportfolio-feminist-art-grade-6", "Visual Arts e-portfolio: Feminist art movement", "ARTS", "Visual Arts", 6, "A Grade 6 Visual Arts e-portfolio: investigation of the feminist art movement, linked to a statement of inquiry, with the artist's own response."],
  ["eportfolio-expressionism-grade-6", "Visual Arts e-portfolio: Expressionism", "ARTS", "Visual Arts", 6, "A Grade 6 Visual Arts e-portfolio on Expressionism (SOI: beauty and uniqueness are found in our differences), with analysis of key works and techniques."],
  ["eportfolio-black-arts-theatre-grade-5", "Drama e-portfolio: Black Arts Movement theatre", "ARTS", "Drama", 5, "A Grade 5 Drama e-portfolio researching the Black Arts Movement theatre and its playwrights."],
];
for (const [slug, title, kind, subjectName, grade, description] of rows) {
  const fileUrl = `/exemplars/${slug}.pdf`;
  const found = await prisma.exemplar.findFirst({ where: { fileUrl } });
  if (found) { console.log("EXISTS", slug); continue; }
  const e = await prisma.exemplar.create({ data: { title, kind, subjectName, grade, description, fileUrl, fileName: `${title} (Grade ${grade}).pdf` } });
  console.log("CREATED", slug, e.id);
}
await prisma.$disconnect();
