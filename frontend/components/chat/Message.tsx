type Props = {
  role: "user" | "assistant";
  content: string;
};

export default function Message({ role, content }: Props) {
  return (
    <div
      className={`my-4 ${
        role === "user"
          ? "text-right"
          : "text-left"
      }`}
    >
      <div
        className={`inline-block px-4 py-3 rounded-xl max-w-xl ${
          role === "user"
            ? "bg-blue-500 text-white"
            : "bg-gray-200 text-black"
        }`}
      >
        {content}
      </div>
    </div>
  );
}