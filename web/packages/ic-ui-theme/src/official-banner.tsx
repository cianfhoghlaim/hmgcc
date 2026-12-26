import React from "react";
import {
  IC_ARCHITECTURAL_PALETTE,
  IC_CLASSIFICATION_TOKENS,
  IC_STATUS_TOKENS,
  IC_TYPOGRAPHY_TOKENS,
  type ProtectiveMarking,
} from "./tokens";

export interface OfficialClassificationBannerProps {
  classification?: ProtectiveMarking;
  additionalSelectors?: string;
  inline?: boolean;
}

/**
 * Accessible UKIC `ic-classification-banner` React implementation.
 * Preserves the exact screen-reader offscreen announcement pattern from `@ukic/web-components`.
 */
export function OfficialClassificationBanner({
  classification = "official",
  additionalSelectors = "",
  inline = true,
}: OfficialClassificationBannerProps): React.ReactElement {
  const token = IC_CLASSIFICATION_TOKENS[classification];
  const fullLabel = additionalSelectors ? `${token.label} — ${additionalSelectors}` : token.label;

  return (
    <div
      role="banner"
      aria-label="Protective marking"
      data-classification={classification}
      style={{
        position: inline ? "static" : "fixed",
        left: inline ? undefined : 0,
        bottom: inline ? undefined : 0,
        width: "100%",
        minHeight: "1.65rem",
        backgroundColor: token.background,
        color: token.foreground,
        fontFamily: IC_TYPOGRAPHY_TOKENS.bodyFamily,
        fontSize: "0.75rem",
        fontWeight: 700,
        letterSpacing: "0.05rem",
        textTransform: "uppercase",
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        padding: "0.2rem 1rem",
        boxSizing: "border-box",
        zIndex: 200,
      }}
    >
      <span
        style={{
          position: "absolute",
          left: "-9999px",
          width: "1px",
          height: "1px",
          overflow: "hidden",
        }}
      >
        The protective marking of this page is:{" "}
      </span>
      <span>{fullLabel}</span>
    </div>
  );
}

export type IcStatusVariant = keyof typeof IC_STATUS_TOKENS;

export function IcStatusPill({
  variant,
  children,
}: {
  variant: IcStatusVariant;
  children: React.ReactNode;
}): React.ReactElement {
  const tok = IC_STATUS_TOKENS[variant];
  return (
    <span
      style={{
        display: "inline-flex",
        alignItems: "center",
        padding: "0.15rem 0.55rem",
        borderRadius: "3px",
        fontFamily: IC_TYPOGRAPHY_TOKENS.codeFamily,
        fontSize: "0.75rem",
        fontWeight: 600,
        backgroundColor: tok.bg,
        color: tok.fg,
        border: `1px solid ${tok.border}`,
      }}
    >
      {children}
    </span>
  );
}

export function IcSectionCard({
  title,
  subtitle,
  children,
}: {
  title: string;
  subtitle?: string;
  children: React.ReactNode;
}): React.ReactElement {
  return (
    <section
      style={{
        backgroundColor: IC_ARCHITECTURAL_PALETTE.arch20,
        border: `1px solid ${IC_ARCHITECTURAL_PALETTE.arch200}`,
        borderTop: `3px solid ${IC_ARCHITECTURAL_PALETTE.actionBlue800}`,
        borderRadius: "4px",
        padding: "1rem 1.2rem",
        fontFamily: IC_TYPOGRAPHY_TOKENS.bodyFamily,
        color: IC_ARCHITECTURAL_PALETTE.arch950,
      }}
    >
      <h3
        style={{
          fontFamily: IC_TYPOGRAPHY_TOKENS.headingFamily,
          fontSize: "1.05rem",
          fontWeight: 700,
          margin: "0 0 0.25rem 0",
        }}
      >
        {title}
      </h3>
      {subtitle ? (
        <p
          style={{
            fontSize: "0.83rem",
            color: IC_ARCHITECTURAL_PALETTE.arch600,
            margin: "0 0 0.75rem 0",
          }}
        >
          {subtitle}
        </p>
      ) : null}
      {children}
    </section>
  );
}

export function IcCodePanel({ content }: { content: string }): React.ReactElement {
  return (
    <pre
      style={{
        backgroundColor: IC_ARCHITECTURAL_PALETTE.arch900,
        color: IC_ARCHITECTURAL_PALETTE.arch80,
        fontFamily: IC_TYPOGRAPHY_TOKENS.codeFamily,
        fontSize: "0.78rem",
        lineHeight: 1.45,
        padding: "0.85rem 1rem",
        borderRadius: "4px",
        borderLeft: `4px solid ${IC_CLASSIFICATION_TOKENS.official.background}`,
        overflowX: "auto",
        whiteSpace: "pre-wrap",
        margin: 0,
      }}
    >
      {content}
    </pre>
  );
}
