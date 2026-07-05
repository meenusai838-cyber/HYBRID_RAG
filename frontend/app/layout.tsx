import "./globals.css";
import Navbar from "@/components/layout/Navbar";
import Sidebar from "@/components/layout/Sidebar";

export const metadata = {
  title: "Hybrid RAG AI",
  description: "AI Document Assistant",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>

        <Navbar />

        <div className="flex h-[calc(100vh-64px)]">

          <Sidebar />

          <main className="flex-1 p-6 overflow-auto">
            {children}
          </main>

        </div>

      </body>
    </html>
  );
}