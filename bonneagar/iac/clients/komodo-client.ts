// bonneagar/iac/clients/komodo-client.ts — Typed Komodo v2.1+ Outbound PKI Client

export interface KomodoStackSummary {
  id?: string;
  name: string;
  serverId: string;
  runDirectory: string;
  filePaths: string[];
  tags: string[];
}

export interface KomodoClientOptions {
  baseUrl: string;
  apiKey?: string;
  apiSecret?: string;
}

export class KomodoClient {
  private readonly baseUrl: string;
  private readonly apiKey: string;
  private readonly apiSecret: string;

  constructor(opts: KomodoClientOptions) {
    this.baseUrl = opts.baseUrl.replace(/\/+$/, "");
    this.apiKey = opts.apiKey ?? "";
    this.apiSecret = opts.apiSecret ?? "";
  }

  private headers(): Record<string, string> {
    const h: Record<string, string> = { "Content-Type": "application/json" };
    if (this.apiKey && this.apiSecret) {
      h["X-Api-Key"] = this.apiKey;
      h["X-Api-Secret"] = this.apiSecret;
    }
    return h;
  }

  async ping(timeoutMs = 2000): Promise<{ reachable: boolean; version?: string }> {
    const ctrl = new AbortController();
    const timer = setTimeout(() => ctrl.abort(), timeoutMs);
    try {
      const res = await fetch(`${this.baseUrl}/version`, {
        headers: this.headers(),
        signal: ctrl.signal,
      });
      if (!res.ok) return { reachable: false };
      const version = (await res.text()).trim();
      return { reachable: true, version };
    } catch {
      return { reachable: false };
    } finally {
      clearTimeout(timer);
    }
  }

  async rpc<TReq, TRes>(endpoint: "read" | "write" | "execute", type: string, params: TReq): Promise<TRes> {
    const res = await fetch(`${this.baseUrl}/${endpoint}`, {
      method: "POST",
      headers: this.headers(),
      body: JSON.stringify({ type, params }),
    });
    if (!res.ok) {
      throw new Error(`Komodo ${endpoint}/${type} failed: HTTP ${res.status}`);
    }
    return (await res.json()) as TRes;
  }

  async listStacks(): Promise<KomodoStackSummary[]> {
    return this.rpc<Record<string, never>, KomodoStackSummary[]>("read", "ListStacks", {});
  }
}
