export default function TypingIndicator() {
  return (
    <div className="flex justify-start mb-4">
      <div className="bg-gray-100 rounded-xl px-4 py-3 shadow-md">
        <span className="animate-pulse">
          🤖 Thinking...
        </span>
      </div>
    </div>
  );
}