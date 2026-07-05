"use client";

import { useState } from "react";

type Props = {
  onSend: (message: string) => void;
};

export default function ChatInput({ onSend }: Props) {
  const [question, setQuestion] = useState("");

  const handleSend = () => {
    if (!question.trim()) return;

    onSend(question);
    setQuestion("");
  };

  return (
    <div className="flex gap-2 mt-4">
      <input
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        placeholder="Ask about your PDF..."
        className="flex-1 border rounded-lg px-4 py-2"
      />

      <button
        onClick={handleSend}
        className="bg-blue-600 text-white px-5 rounded-lg"
      >
        Send
      </button>
    </div>
  );
}