"use client";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { clsx } from "clsx";
const navItems = [
  { href: "/feed", label: "Лента", icon: "📰" }, { href: "/messages", label: "Сообщения", icon: "💬" },
  { href: "/friends", label: "Друзья", icon: "👥" }, { href: "/groups", label: "Группы", icon: "🏘️" },
  { href: "/profile", label: "Профиль", icon: "👤" }, { href: "/settings", label: "Настройки", icon: "⚙️" },
];
export default function Sidebar() {
  const pathname = usePathname();
  return (
    <aside className="hidden lg:flex flex-col w-64 h-screen sticky top-0 border-r border-[var(--color-border)] bg-[var(--color-surface)] p-4">
      <Link href="/feed" className="flex items-center gap-3 px-4 py-3 mb-6">
        <div className="w-10 h-10 rounded-xl bg-[var(--color-primary)] flex items-center justify-center text-white font-bold text-lg">С</div>
        <span className="text-xl font-bold">СотСеть</span>
      </Link>
      <nav className="flex-1 space-y-1">
        {navItems.map((item) => (<Link key={item.href} href={item.href} className={clsx("nav-link", pathname.startsWith(item.href) && "nav-link-active")}>
          <span className="text-xl">{item.icon}</span><span>{item.label}</span></Link>))}
      </nav>
      <button className="btn-primary w-full mt-4">Новая запись</button>
    </aside>
  );
}
