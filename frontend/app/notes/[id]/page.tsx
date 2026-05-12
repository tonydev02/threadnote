type NotePageProps = {
  params: {
    id: string;
  };
};

export default function NotePage({ params }: NotePageProps) {
  return (
    <section className="space-y-6">
      <div className="space-y-2">
        <p className="text-xs font-medium uppercase text-muted-foreground">Note</p>
        <h1 className="text-3xl font-semibold tracking-normal">{params.id}</h1>
        <p className="max-w-2xl text-sm leading-6 text-muted-foreground">
          The bullet editor will load this note and its blocks in later phases.
        </p>
      </div>

      <div className="rounded-lg border p-6">
        <div className="space-y-3">
          <div className="h-4 w-2/3 rounded bg-muted" />
          <div className="ml-6 h-4 w-1/2 rounded bg-muted" />
          <div className="h-4 w-3/5 rounded bg-muted" />
        </div>
      </div>
    </section>
  );
}
