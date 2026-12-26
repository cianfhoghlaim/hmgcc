// bonneagar/iac/clients/infisical-client.ts — Typed Infisical v0.167.8 camelCase REST Client

export interface InfisicalClientOptions {
  baseUrl: string;
  projectId: string;
  environment: string;
  clientId?: string;
  clientSecret?: string;
}

export class InfisicalClient {
  private readonly baseUrl: string;
  private readonly projectId: string;
  private readonly environment: string;
  private readonly clientId: string;
  private readonly clientSecret: string;
  private cachedAccessToken: string | null = null;

  constructor(opts: InfisicalClientOptions) {
    this.baseUrl = opts.baseUrl.replace(/\/+$/, "");
    this.projectId = opts.projectId;
    this.environment = opts.environment;
    this.clientId = opts.clientId ?? "";
    this.clientSecret = opts.clientSecret ?? "";
  }

  async loginUniversalAuth(): Promise<string> {
    if (this.cachedAccessToken) return this.cachedAccessToken;
    if (!this.clientId || !this.clientSecret) {
      throw new Error("INFISICAL_CLIENT_ID and INFISICAL_CLIENT_SECRET are required.");
    }
    const res = await fetch(`${this.baseUrl}/api/v1/auth/universal-auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ clientId: this.clientId, clientSecret: this.clientSecret }),
    });
    if (!res.ok) throw new Error(`Infisical Universal Auth failed: HTTP ${res.status}`);
    const data = (await res.json()) as { accessToken: string };
    this.cachedAccessToken = data.accessToken;
    return data.accessToken;
  }

  async getSecret(secretKey: string, secretPath = "/"): Promise<string | null> {
    const token = await this.loginUniversalAuth();
    const qs = new URLSearchParams({
      projectId: this.projectId,
      environment: this.environment,
      secretPath,
      type: "shared",
      expandSecretReferences: "true",
      includeImports: "true",
    });
    const res = await fetch(
      `${this.baseUrl}/api/v4/secrets/${encodeURIComponent(secretKey)}?${qs.toString()}`,
      { headers: { Authorization: `Bearer ${token}` } },
    );
    if (res.status === 404) return null;
    if (!res.ok) throw new Error(`Infisical getSecret(${secretPath}/${secretKey}) failed: HTTP ${res.status}`);
    const body = (await res.json()) as { secret?: { secretValue?: string } };
    return body.secret?.secretValue ?? null;
  }
}
