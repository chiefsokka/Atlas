import { PrismaClient } from "@prisma/client";
const prisma = new PrismaClient();
const fileUrl = "/exemplars/design-eportfolio-grade-7.pdf";
const found = await prisma.exemplar.findFirst({ where: { fileUrl } });
if (found) console.log("EXISTS", found.id);
else {
  const e = await prisma.exemplar.create({ data: {
    title: "Design e-portfolio journal",
    kind: "ARTS",
    subjectName: "Design",
    grade: 7,
    description: "A Grade 7 MYP Design e-portfolio journal, showing the full design cycle from investigation to evaluation.",
    fileUrl,
    fileName: "Design e-portfolio journal (Grade 7).pdf",
  }});
  console.log("CREATED", e.id);
}
await prisma.$disconnect();
