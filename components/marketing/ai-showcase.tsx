"use client";

import { motion } from "framer-motion";
import { Sparkles } from "lucide-react";

/** Split-screen mockup of the AI assistant in action. */
export function AiShowcase() {
  return (
    <div className="grid items-center gap-12 md:grid-cols-2">
      <div>
        <p className="flex items-center gap-2 text-sm font-medium text-accent">
          <Sparkles className="h-4 w-4" aria-hidden /> AI Assistant
        </p>
        <h2 className="mt-3 font-display text-3xl text-text-primary">
          A tutor that never sleeps.
        </h2>
        <p className="mt-4 text-text-body">
          Ask anything across your eight subject groups. The Atlas assistant explains concepts,
          checks your understanding, and walks you through problems step by step — grounded in
          the MYP criteria your work is actually marked against.
        </p>
      </div>

      <motion.div
        initial={{ opacity: 0, x: 24 }}
        whileInView={{ opacity: 1, x: 0 }}
        viewport={{ once: true }}
        transition={{ duration: 0.5 }}
        className="rounded-card border border-border bg-bg p-4 shadow-card"
        aria-hidden
      >
        <div className="space-y-3">
          <div className="ml-auto max-w-[80%] rounded-card rounded-br-sm bg-accent px-4 py-2.5 text-sm text-white">
            Can you explain how to balance redox equations?
          </div>
          <div className="max-w-[85%] rounded-card rounded-bl-sm bg-surface px-4 py-2.5 text-sm text-text-body">
            Of course — let&apos;s build it up step by step. First, can you tell me what happens
            to electrons in oxidation? Once we have that, the half-equation method will click
            into place…
          </div>
          <div className="ml-auto max-w-[80%] rounded-card rounded-br-sm bg-accent px-4 py-2.5 text-sm text-white">
            Oxidation means losing electrons!
          </div>
          <div className="max-w-[85%] rounded-card rounded-bl-sm bg-surface px-4 py-2.5 text-sm text-text-body">
            Exactly. Now let&apos;s apply that to the iron half-equation…
          </div>
        </div>
      </motion.div>
    </div>
  );
}
