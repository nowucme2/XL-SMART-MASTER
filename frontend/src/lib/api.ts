const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000/api/v1";

export type DashboardSummary = { projects_total: number; active_projects: number; closed_projects: number; organizations_total: number; users_total: number; evidence_pending: number; compliance_percent: number };
export type Project = { id: number; name: string; description?: string; status: string; organization_id: number; consultant_id?: number; client_id?: number; created_at: string; updated_at: string };

export async function apiFetch<T>(path: string, token?: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_URL}${path}`, { ...init, headers: { "Content-Type": "application/json", ...(token ? { Authorization: `Bearer ${token}` } : {}), ...init?.headers }, cache: "no-store" });
  if (!response.ok) throw new Error(await response.text());
  return response.json() as Promise<T>;
}
