"use client";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { clsx } from "clsx";
const items = [{ href: "/feed", label: "Лента", icon: "📰" }, { href: "/messages", label: "Чаты", icon: "💬" },
               { href: "/friends", label: "Друзья", icon: "👥" }, { href: "/groups", label: "Группы", icon: "🏘️" }, { href: "/profile", label: "Я", icon: "👤" }];
export default function MobileNav() {
  const pathname = usePathname();
  return (
    <nav className="lg:hidden fixed bottom-0 left-0 right-0 z-50 bg-[var(--color-bg)] border-t border-[var(--color-border)]">
      <div className="flex items-center justify-around h-16">
        {items.map((item) => (<Link key={item.href} href={item.href} className={clsx("flex flex-col items-center gap-0.5 px-3 py-2 rounded-xl transition-colors", pathname.startsWith(item.href) ? "text-[var(--color-primary)]" : "text-[var(--color-text-secondary)]")}>
          <span className="text-xl">{item.icon}</span><span className="text-[10px] font-medium">{item.label}</span></Link>))}
      </div>
    </nav>
  );
}
