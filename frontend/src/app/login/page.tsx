"use client";
import Link from "next/link";
import { useState } from "react";
export default function LoginPage() {
  const [login, setLogin] = useState(""); const [password, setPassword] = useState(""); const [error, setError] = useState(""); const [loading, setLoading] = useState(false);
  const handleSubmit = async (e: React.FormEvent) => { e.preventDefault(); setError(""); setLoading(true);
    try { const res = await fetch(`${process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api/v1"}/auth/login`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ login, password }) });
      const data = await res.json(); if (!res.ok) { setError(data.detail || "Ошибка входа"); setLoading(false); return; }
      localStorage.setItem("sotset_token", data.access_token); localStorage.setItem("sotset_refresh", data.refresh_token); window.location.href = "/feed";
    } catch { setError("Ошибка сети"); } setLoading(false); };
  return (<div className="min-h-screen flex items-center justify-center bg-[var(--color-surface)] px-4"><div className="w-full max-w-md">
    <div className="text-center mb-8"><div className="w-16 h-16 rounded-2xl bg-[var(--color-primary)] flex items-center justify-center text-white font-bold text-2xl mx-auto mb-4">С</div>
      <h1 className="text-3xl font-bold">СотСеть</h1><p className="text-[var(--color-text-secondary)] mt-2">Войдите в свой аккаунт</p></div>
    <form onSubmit={handleSubmit} className="card space-y-4">
      {error && <div className="bg-red-50 text-red-600 px-4 py-3 rounded-xl text-sm">{error}</div>}
      <div><label className="block text-sm font-medium mb-1.5">Email или имя пользователя</label><input type="text" value={login} onChange={(e) => setLogin(e.target.value)} className="input-field" placeholder="user@example.com" required /></div>
      <div><label className="block text-sm font-medium mb-1.5">Пароль</label><input type="password" value={password} onChange={(e) => setPassword(e.target.value)} className="input-field" placeholder="••••••••" required /></div>
      <button type="submit" className="btn-primary w-full" disabled={loading}>{loading ? "Вход..." : "Войти"}</button>
      <div className="flex items-center justify-between text-sm"><Link href="/register" className="text-[var(--color-primary)] hover:underline">Регистрация</Link></div>
    </form></div></div>);
}
