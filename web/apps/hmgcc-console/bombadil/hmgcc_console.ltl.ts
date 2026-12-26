/**
 * Antithesis Bombadil (`@antithesishq/bombadil`) Linear Temporal Logic (LTL) UI Specification
 * for the UKIC `ic-ui-kit` HMGCC Sovereign Analyst Console (`http://127.0.0.1:3088`).
 */

import { always, eventually } from "@antithesishq/bombadil";
import { extract } from "@antithesishq/bombadil/browser";

export {
  noHttpErrorCodes,
  noUncaughtExceptions,
  noUnhandledPromiseRejections,
} from "@antithesishq/bombadil/browser/defaults";

const documentTitle = extract((state) => state.document.title ?? "");

const bodyInnerText = extract((state) => state.document.body?.innerText ?? "");

const protectiveBannerCount = extract(
  (state) => state.document.querySelectorAll('[aria-label="Protective marking"]').length,
);

const hasErrorBoundaryText = extract((state) => {
  const text = state.document.body?.innerText ?? "";
  return (
    text.includes("Something went wrong") ||
    text.includes("Unhandled Runtime Error") ||
    text.includes("SyntaxError: JSON")
  );
});

const hasDisallowedCloudOrSecretLeak = extract((state) => {
  const text = state.document.body?.innerText ?? "";
  return (
    text.includes("BEGIN OPENSSH PRIVATE KEY") ||
    text.includes("BEGIN RSA PRIVATE KEY") ||
    text.includes("generativelanguage.googleapis.com") ||
    text.includes("api.openai.com")
  );
});

const domNodeCount = extract((state) => state.resources.dom_nodes);

/**
 * Liveness: Console must hydrate with a `UK OFFICIAL` document title and non-empty body within 10s.
 */
export const consoleHydratedWithOfficialTitle = always(() =>
  eventually(
    () => documentTitle.current.includes("UK OFFICIAL") && bodyInnerText.current.trim().length > 0,
  ).within(10, "seconds"),
);

/**
 * Safety: Top and bottom UKIC `Protective marking` banners (`UK OFFICIAL`) must always remain mounted.
 */
export const ukOfficialProtectiveBannersAlwaysVisible = always(
  () => protectiveBannerCount.current >= 2,
);

/**
 * Safety: Zero React runtime error boundaries or HTML-fallthrough JSON syntax failures.
 */
export const zeroRuntimeOrJsonErrors = always(() => !hasErrorBoundaryText.current);

/**
 * Safety: Zero private vault keys or external public-cloud LLM endpoint leaks in rendered DOM.
 */
export const zeroCloudEgressOrSecretLeaksInDom = always(
  () => !hasDisallowedCloudOrSecretLeak.current,
);

/**
 * Safety: Bounded DOM node count across autonomous navigation across all 5 analyst views.
 */
export const boundedDomNodes = always(() => domNodeCount.current < 80_000);
