export type AgUiEventType =
  | "RUN_STARTED"
  | "STATE_SNAPSHOT"
  | "CUSTOM"
  | "TEXT_MESSAGE_START"
  | "TEXT_MESSAGE_CONTENT"
  | "TEXT_MESSAGE_END"
  | "RUN_FINISHED";

export interface AgUiStreamEvent {
  type: AgUiEventType;
  threadId: string;
  runId: string;
  timestamp: string;
  name?: string;
  messageId?: string;
  delta?: string;
  snapshot?: Record<string, unknown>;
  value?: Record<string, unknown>;
}

export interface HmgccChallengeRecord {
  challengeId: string;
  documentRef: string;
  title: string;
  status: "active_jan14_2027_bid" | "sibling_poc_ready" | "policy_baseline";
  stage1Deadline: string;
  stage2Deadline: string;
  budgetGbpExVat: number;
  durationWeeks: number;
  minimumTrl: number;
  targetTrl: number;
  airgapConstraint: string;
  ipTerms: string;
  essentialRequirements: string[];
  desirableRequirements: string[];
}

export interface FuturePlanRecord {
  planId: string;
  code: string;
  title: string;
  trlTrajectory: string;
  phase1CapexGbp: number;
  followOnCommercialTargetGbp: string;
  sharedPlatformReusePct: number;
  targetSponsorsAndMarkets: string[];
  coreRepoModules: string[];
  summary: string;
}
