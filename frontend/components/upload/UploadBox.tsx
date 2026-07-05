"use client";

import { useState } from "react";
import { uploadPDF } from "@/services/upload";

export default function UploadBox() {
  const [uploading, setUploading] = useState(false);
  const [message, setMessage] = useState("");

  const handleFile = async (
    e: React.ChangeEvent<HTMLInputElement>
  ) => {
    if (!e.target.files?.length) return;

    const file = e.target.files[0];

    setUploading(true);
    setMessage("");

    try {
      const result = await uploadPDF(file);

      setMessage(result.message || "PDF uploaded successfully!");
    } catch (error) {
      console.error(error);
      setMessage("Upload Failed");
    }

    setUploading(false);
  };

  return (
    <div className="max-w-3xl mx-auto mt-10">

      <div className="border-2 border-dashed border-gray-400 rounded-xl p-12 text-center hover:border-blue-500 transition">

        <h2 className="text-2xl font-bold">
          Upload PDF
        </h2>

        <p className="text-gray-500 mt-2">
          Drag & Drop or Select a PDF
        </p>

        <input
          type="file"
          accept=".pdf"
          onChange={handleFile}
          className="mt-6"
        />

        {uploading && (
          <p className="mt-4 text-blue-600">
            Uploading...
          </p>
        )}

        {message && (
          <p className="mt-4 text-green-600">
            {message}
          </p>
        )}

      </div>

    </div>
  );
}