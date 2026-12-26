// bonneagar/iac/pulumi/oci/index.ts — Declarative Sovereign OCI Enclave Outputs
export const enclaveProfile = {
  topology: "sovereign-oci-wireguard-enclave",
  inboundPublicAppPorts: [],
  wireguardTunnelUdpPort: 51820,
  controlPlaneStacks: ["pangolin", "komodo", "infisical"],
  workloadStacks: ["hmgcc-poc", "hmgcc-web", "hmgcc-dagster", "bailo", "gaffer", "stroom", "cyberchef", "lakehouse"],
  pulumiCloudAllowed: false,
};
