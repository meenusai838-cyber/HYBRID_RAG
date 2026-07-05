export default function Navbar() {
  return (
    <header className="h-16 border-b bg-white flex items-center justify-between px-6">

      <h1 className="text-2xl font-bold">
        🧠 Hybrid RAG AI
      </h1>

      <div className="flex items-center gap-4">

        <button className="hover:text-blue-600">
          🌙
        </button>

        <button className="hover:text-blue-600">
          👤
        </button>

      </div>

    </header>
  );
}