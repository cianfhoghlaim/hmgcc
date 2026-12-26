/**
 * UKIC Intelligence Community UI Kit (`@ukic/web-components`) canonical design tokens.
 * Derived directly from UKIC open-source MIT/OGLv3 global token definitions.
 */

export type ProtectiveMarking =
  | "default"
  | "official"
  | "official-sensitive"
  | "secret"
  | "top-secret";

export const IC_CLASSIFICATION_TOKENS: Record<
  ProtectiveMarking,
  { background: string; foreground: string; label: string }
> = {
  default: {
    background: "#616161",
    foreground: "#ffffff",
    label: "PROTECTIVE MARKING NOT SET",
  },
  official: {
    background: "#2b71c7",
    foreground: "#ffffff",
    label: "UK OFFICIAL",
  },
  "official-sensitive": {
    background: "#2b71c7",
    foreground: "#ffffff",
    label: "UK OFFICIAL-SENSITIVE",
  },
  secret: {
    background: "#f39c2c",
    foreground: "#0b0c0c",
    label: "UK SECRET",
  },
  "top-secret": {
    background: "#aa0000",
    foreground: "#ffffff",
    label: "UK TOP SECRET",
  },
};

export const IC_ARCHITECTURAL_PALETTE = {
  arch20: "#f9fafa",
  arch40: "#f4f4f5",
  arch60: "#eeeff0",
  arch80: "#e8e9eb",
  arch100: "#e1e3e5",
  arch200: "#c4c8cd",
  arch400: "#8a919b",
  arch600: "#575e68",
  arch700: "#41464d",
  arch800: "#2c2f34",
  arch900: "#17191c",
  arch950: "#0b0c0c",
  darkBlue700: "#0c213a",
  darkBlue500: "#192b50",
  actionBlue800: "#1759bc",
  focusInner: "#0044d7",
  focusOuter: "#80a1e8",
} as const;

export const IC_STATUS_TOKENS = {
  success: { fg: "#00703c", bg: "#e8fef3", border: "#00703c" },
  warning: { fg: "#d07932", bg: "#fffbd8", border: "#d07932" },
  error: { fg: "#d4351c", bg: "#ffe4e3", border: "#d4351c" },
  info: { fg: "#124db3", bg: "#e1f0fc", border: "#1759bc" },
  anomalous: { fg: "#7c25c2", bg: "#f9f2ff", border: "#7c25c2" },
} as const;

export const IC_TYPOGRAPHY_TOKENS = {
  headingFamily: '"Nunito Sans", "Helvetica Neue", Arial, sans-serif',
  bodyFamily: '"Open Sans", "Helvetica Neue", Arial, sans-serif',
  codeFamily: '"Source Code Pro", ui-monospace, SFMono-Regular, monospace',
} as const;

export const IC_UI_KIT_CSS_VARIABLES = `
:root {
  --ic-architectural-20: #f9fafa;
  --ic-architectural-40: #f4f4f5;
  --ic-architectural-80: #e8e9eb;
  --ic-architectural-100: #e1e3e5;
  --ic-architectural-200: #c4c8cd;
  --ic-architectural-600: #575e68;
  --ic-architectural-800: #2c2f34;
  --ic-architectural-900: #17191c;
  --ic-architectural-950: #0b0c0c;
  --ic-dark-blue-700: #0c213a;
  --ic-dark-blue-500: #192b50;
  --ic-blue-800: #1759bc;
  --ic-classification-official: #2b71c7;
  --ic-status-success-default: #00703c;
  --ic-status-success-light: #e8fef3;
  --ic-status-warning-default: #d07932;
  --ic-status-warning-light: #fffbd8;
  --ic-status-error-default: #d4351c;
  --ic-status-error-light: #ffe4e3;
  --ic-status-info-default: #124db3;
  --ic-status-info-light: #e1f0fc;
  --ic-status-anomalous-default: #7c25c2;
  --ic-status-anomalous-light: #f9f2ff;
  --ic-font-heading-family: "Nunito Sans", "Helvetica Neue", Arial, sans-serif;
  --ic-font-body-family: "Open Sans", "Helvetica Neue", Arial, sans-serif;
  --ic-font-code-family: "Source Code Pro", ui-monospace, monospace;
}
`;
