# Making the Atlas AI tutor an MYP specialist

The tutor lives in `lib/myp-tutor.ts` (what it knows) and `lib/anthropic.ts` (which model answers).
Every message already goes through the same three layers, in this order of effort and payoff.

## Layer 1: MYP prompt and student context (done, works today)

Each request sends the model:

- an MYP system prompt: the eight subject groups and their A to D criteria, 1 to 7 grade boundaries, achievement bands,
  key concepts, global contexts, ATL skills and command terms, plus teaching rules (guide, do not hand over answers;
  never invent past papers or mark schemes; stay on school topics);
- the student's MYP year, subjects and target grades;
- relevant lessons and flashcards from the Atlas library (Layer 2).

To use it, set `ANTHROPIC_API_KEY` (and optionally `ANTHROPIC_MODEL`) in Vercel: Project, Settings, Environment Variables,
then redeploy. Edit the prompt in `lib/myp-tutor.ts`. An admin can also replace it at runtime in Platform Settings
(`systemPromptOverride`).

## Layer 2: Teach it your content (retrieval)

Everything the admin uploads (lessons with descriptions, flashcard decks) is searched for each question and handed to the
tutor as reference. So the more good content you add in the admin portal, the better and more "Atlas-specific" the answers get.
Write lesson descriptions as short summaries of the content, because that text is what gets matched.
When the library has hundreds of items, replace the keyword search in `libraryContext()` with embeddings and pgvector
(Neon supports it). The function signature stays the same.

## Layer 3: Your own trained model (optional)

Be aware: for factual accuracy, Layers 1 and 2 usually beat fine-tuning. Fine-tune only to lock in tone, format and
Socratic style, or to run a cheaper model. Anthropic does not offer general self-serve fine-tuning for Claude, so a trained
model means hosting a different model and pointing Atlas at it.

1. **Collect data.** 300 to 1,000 high-quality tutoring conversations: a student question, then a good MYP-style reply that
   guides, uses criteria language and ends with a check question. Write them yourself or with teachers, or generate drafts with
   Claude and have a teacher correct them. Do not use copyrighted IB papers or mark schemes without permission.
2. **Format as JSONL**, one conversation per line:
   `{"messages":[{"role":"system","content":"<short MYP tutor prompt>"},{"role":"user","content":"..."},{"role":"assistant","content":"..."}]}`
3. **Train** with a provider that supports chat fine-tuning, for example OpenAI, Together AI, Fireworks, or a Hugging Face
   model on your own GPU. Keep 10 percent of examples aside to test.
4. **Host it behind an OpenAI-compatible `/chat/completions` URL** (all of the above give you one; vLLM and Ollama do too).
5. **Point Atlas at it** by adding these environment variables in Vercel (and `.env.local` for local work), then redeploy:

   | Variable | Example |
   | --- | --- |
   | `TUTOR_API_URL` | `https://api.together.xyz/v1/chat/completions` |
   | `TUTOR_API_KEY` | your provider key |
   | `TUTOR_MODEL` | your fine-tuned model id |

   When `TUTOR_API_URL` is set, the tutor uses that model instead of Claude. The MYP prompt, student context and library
   retrieval are still sent, so you keep Layers 1 and 2. Remove the variable to go back to Claude.
6. **Evaluate before switching.** Ask 30 real student questions to both models and have a teacher pick the better answers.

## Related settings

- Daily message limit per student and the model name are in Platform Settings (admin portal).
- Chat is a premium feature: students need an active trial or subscription.
