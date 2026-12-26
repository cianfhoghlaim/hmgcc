// bonneagar/iac/pulumi/onprem/index.ts — Disconnected Wired HMGCC On-Prem Enclave Outputs
export const airgapApplianceProfile = {
  topology: "disconnected-wired-airgap-enclave",
  dockerNetworkInternal: true,
  wifiEnabled: false,
  bluetoothEnabled: false,
  clearanceScope: "RESTRICTED",
  airgapStacks: [
    "hmgcc-poc",
    "hmgcc-web",
    "hmgcc-dagster",
    "bailo",
    "gaffer",
    "stroom",
    "cyberchef",
    "lakehouse",
    "unsloth-serve",
    "docling-serve",
  ],
  pulumiCloudAllowed: false,
};
