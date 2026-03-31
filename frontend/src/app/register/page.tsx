"use client";
import Link from "next/link";
import { useState } from "react";
export default function RegisterPage() {
  const [form, setForm] = useState({ email: "", username: "", password: "", confirmPassword: "", first_name: "", last_name: "" });
  const [error, setError] = useState(""); const [loading, setLoading] = useState(false);
  const update = (field: string, value: string) => setForm((prev) => ({ ...prev, [field]: value }));
  const handleSubmit = async (e: React.FormEvent) => { e.preventDefault(); setError("");
    if (form.password !== form.confirmPassword) { setError("Пароли не совпадают"); return; }
    if (form.password.length < 8) { setError("Пароль должен быть не менее 8 символов"); return; }
    setLoading(true);
    try { const res = await fetch(`${process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api/v1"}/auth/register`, { method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email: form.email, username: form.username, password: form.password, first_name: form.first_name, last_name: form.last_name }) });
      const data = await res.json(); if (!res.ok) { setError(data.detail || "Ошибка регистрации"); setLoading(false); return; }
      window.location.href = "/login";
    } catch { setError("Ошибка сети"); } setLoading(false); };
  return (<div className="min-h-screen flex items-center justify-center bg-[var(--color-surface)] px-4 py-8"><div className="w-full max-w-md">
    <div className="text-center mb-8"><div className="w-16 h-16 rounded-2xl bg-[var(--color-primary)] flex items-center justify-center text-white font-bold text-2xl mx-auto mb-4">С</div>
      <h1 className="text-3xl font-bold">Регистрация</h1></div>
    <form onSubmit={handleSubmit} className="card space-y-4">
      {error && <div className="bg-red-50 text-red-600 px-4 py-3 rounded-xl text-sm">{error}</div>}
      <div className="grid grid-cols-2 gap-3"><div><label className="block text-sm font-medium mb-1.5">Имя</label><input type="text" value={form.first_name} onChange={(e) => update("first_name", e.target.value)} className="input-field" /></div>
        <div><label className="block text-sm font-medium mb-1.5">Фамилия</label><input type="text" value={form.last_name} onChange={(e) => update("last_name", e.target.value)} className="input-field" /></div></div>
      <div><label className="block text-sm font-medium mb-1.5">Имя пользователя</label><input type="text" value={form.username} onChange={(e) => update("username", e.target.value)} className="input-field" required /></div>
      <div><label className="block text-sm font-medium mb-1.5">Email</label><input type="email" value={form.email} onChange={(e) => update("email", e.target.value)} className="input-field" required /></div>
      <div><label className="block text-sm font-medium mb-1.5">Пароль</label><input type="password" value={form.password} onChange={(e) => update("password", e.target.value)} className="input-field" required /></div>
      <div><label className="block text-sm font-medium mb-1.5">Подтвердите пароль</label><input type="password" value={form.confirmPassword} onChange={(e) => update("confirmPassword", e.target.value)} className="input-field" required /></div>
      <button type="submit" className="btn-primary w-full" disabled={loading}>{loading ? "Регистрация..." : "Зарегистрироваться"}</button>
      <p className="text-center text-sm text-[var(--color-text-secondary)]">Уже есть аккаунт? <Link href="/login" className="text-[var(--color-primary)] hover:underline">Войти</Link></p>
    </form></div></div>);
}
