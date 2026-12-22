// Types mirror what search_eval/api.py returns. Every number comes from the server.

export interface AppConfig {
  service: string;
  version: string;
}

export class ApiError extends Error {}

// BASE_URL is Vite's `base` and always ends in "/", so the API is found under
// the same prefix as the page.
const API_ROOT = `${import.meta.env.BASE_URL}api`;

async function request<T>(method: string, path: string, body?: unknown): Promise<T> {
  const resp = await fetch(`${API_ROOT}${path}`, {
    method,
    headers: body === undefined ? undefined : { 'Content-Type': 'application/json' },
    body: body === undefined ? undefined : JSON.stringify(body),
  });
  const data = await resp.json().catch(() => ({}));
  if (!resp.ok) {
    throw new ApiError(data.error ?? `The server answered ${resp.status}.`);
  }
  return data as T;
}

export const api = {
  config: () => request<AppConfig>('GET', '/config'),
};
