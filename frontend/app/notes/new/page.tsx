export default function NewNotePage() {
  return (
    <section className="space-y-6">
      <div className="space-y-2">
        <h1 className="text-3xl font-semibold tracking-normal">Create note</h1>
        <p className="max-w-2xl text-sm leading-6 text-muted-foreground">
          The note creation form will be wired to the backend in Phase 01.
        </p>
      </div>

      <div className="grid gap-4 rounded-lg border p-6">
        <div>
          <span className="text-xs font-medium uppercase text-muted-foreground">Title</span>
          <div className="mt-2 h-10 rounded-md border bg-muted/30" />
        </div>
        <div>
          <span className="text-xs font-medium uppercase text-muted-foreground">Author</span>
          <div className="mt-2 h-10 rounded-md border bg-muted/30" />
        </div>
      </div>
    </section>
  );
}
