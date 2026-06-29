import { ReactNode } from "react";
export function Card({ title, children }: { title: string; children: ReactNode }) {
  return <section className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm"><h2 className="text-sm font-medium uppercase tracking-wide text-slate-500">{title}</h2><div className="mt-3">{children}</div></section>;
}
