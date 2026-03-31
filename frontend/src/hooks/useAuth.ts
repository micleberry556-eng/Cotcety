"use client";
import { useCallback, useEffect, useState } from "react";
import type { TokenPair, UserPrivate } from "@/types";
import { api } from "@/lib/api";
const TOKEN_KEY = "sotset_token";
const REFRESH_KEY = "sotset_refresh";
export function useAuth() {
  const [user, setUser] = useState<UserPrivate | null>(null);
  const [token, setToken] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const saveTokens = useCallback((tokens: TokenPair) => { localStorage.setItem(TOKEN_KEY, tokens.access_token); localStorage.setItem(REFRESH_KEY, tokens.refresh_token); setToken(tokens.access_token); }, []);
  const logout = useCallback(() => { localStorage.removeItem(TOKEN_KEY); localStorage.removeItem(REFRESH_KEY); setToken(null); setUser(null); }, []);
  const fetchUser = useCallback(async (accessToken: string) => { try { const me = await api.get<UserPrivate>("/users/me", accessToken); setUser(me); } catch { logout(); } }, [logout]);
  useEffect(() => { const stored = localStorage.getItem(TOKEN_KEY); if (stored) { setToken(stored); fetchUser(stored).finally(() => setLoading(false)); } else { setLoading(false); } }, [fetchUser]);
  return { user, token, loading, saveTokens, logout, fetchUser };
}
