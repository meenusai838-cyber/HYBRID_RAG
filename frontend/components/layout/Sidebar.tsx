import Link from "next/link";

export default function Sidebar() {
  return (
    <aside className="w-64 border-r bg-gray-50 h-full p-4">

      <button className="w-full bg-black text-white rounded-lg p-2 mb-6">
        + New Chat
      </button>

      <nav className="space-y-4">

        <Link href="/">🏠 Home</Link><br/>

        <Link href="/upload">📄 Upload PDF</Link><br/>

        <Link href="/chat">💬 Chat</Link><br/>

        <Link href="/documents">📚 Documents</Link><br/>

        <Link href="/graph">🕸 Knowledge Graph</Link><br/>

        <Link href="/settings">⚙ Settings</Link><br/>

        <Link href="/about">ℹ About</Link>

      </nav>

    </aside>
  );
}