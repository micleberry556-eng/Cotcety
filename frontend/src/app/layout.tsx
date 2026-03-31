import type { Metadata } from "next";
import "@/styles/globals.css";
export const metadata: Metadata = { title: "СотСеть — Социальная сеть", description: "Самодостаточная социальная сеть нового поколения" };
export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (<html lang="ru"><body className="min-h-screen">{children}</body></html>);
}
