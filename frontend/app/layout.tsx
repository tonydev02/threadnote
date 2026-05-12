import type { Metadata } from "next";
import Link from "next/link";
import "./globals.css";

export const metadata: Metadata = {
  title: "ThreadNote",
  description: "Infinite outline notes with public and private sharing.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body>
        <div className="min-h-screen bg-background">
          <header className="border-b">
            <nav className="mx-auto flex h-14 max-w-5xl items-center justify-between px-4">
              <Link href="/" className="text-sm font-semibold tracking-wide">
                ThreadNote
              </Link>
              <Link
                href="/notes/new"
                className="rounded-md bg-primary px-3 py-2 text-sm font-medium text-primary-foreground"
              >
                New note
              </Link>
            </nav>
          </header>
          <main className="mx-auto max-w-5xl px-4 py-8">{children}</main>
        </div>
      </body>
    </html>
  );
}
