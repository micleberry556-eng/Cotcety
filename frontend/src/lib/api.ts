const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api/v1";
interface RequestOptions extends RequestInit { token?: string; }
class ApiError extends Error { constructor(public status: number, message: string) { super(message); this.name = "ApiError"; } }
async function request<T>(path: string, options: RequestOptions = {}): Promise<T> {
  const { token, ...fetchOptions } = options;
  const headers: Record<string, string> = { "Content-Type": "application/json", ...(options.headers as Record<string, string>) };
  if (token) headers["Authorization"] = `Bearer ${token}`;
  const res = await fetch(`${API_BASE}${path}`, { ...fetchOptions, headers });
  if (!res.ok) { const body = await res.json().catch(() => ({ detail: res.statusText })); throw new ApiError(res.status, body.detail || res.statusText); }
  if (res.status === 204) return undefined as T;
  return res.json();
}
export const api = {
  get: <T>(path: string, token?: string) => request<T>(path, { method: "GET", token }),
  post: <T>(path: string, body?: unknown, token?: string) => request<T>(path, { method: "POST", body: body ? JSON.stringify(body) : undefined, token }),
  patch: <T>(path: string, body?: unknown, token?: string) => request<T>(path, { method: "PATCH", body: body ? JSON.stringify(body) : undefined, token }),
  delete: <T>(path: string, token?: string) => request<T>(path, { method: "DELETE", token }),
};
export { ApiError };
