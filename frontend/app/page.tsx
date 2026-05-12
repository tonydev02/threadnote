import Link from "next/link";

export default function HomePage() {
  return (
    <section className="space-y-6">
      <div className="space-y-2">
        <h1 className="text-3xl font-semibold tracking-normal">Public notes</h1>
        <p className="max-w-2xl text-sm leading-6 text-muted-foreground">
          Public notes will appear here after the Notes API is implemented in Phase 01.
        </p>
      </div>

      <div className="rounded-lg border bg-muted/40 p-6">
        <p className="text-sm text-muted-foreground">No public notes yet.</p>
      </div>

      <Link href="/notes/new" className="inline-flex text-sm font-medium text-primary">
        Create the first note
      </Link>
    </section>
  );
}
