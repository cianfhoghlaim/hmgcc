# Spec Delta

## ADDED Requirements

### Requirement: Cross-Modal X-Ray Die-Count Versus CyberChef Descriptor Reconciliation and Gaffer Lot Contagion

The system SHALL cross-check physical IC die, coil, and antenna counts segmented from benchtop connector/PCB radiographs against offline CyberChef USB, VESA EDID, and TLV descriptor payloads, and SHALL record multi-hop component-lot relationships in GCHQ Gaffer to identify sibling batches sharing an anomalous hardware lot.

#### Scenario: Dormant dual-die USB cable implant triggers cross-modal mismatch and Gaffer lot alert

- **WHEN** a benchtop X-ray scan reveals an unscheduled secondary silicon die and 2.4 GHz antenna inside a USB-C plug whose captured USB descriptor claims to be a passive or single-chip e-marker cable
- **THEN** the cross-modal reconciler SHALL flag a `CRITICAL` `COVERT_IMPLANT_DETECTED` finding gated by `requires_hitl_confirmation = True` and log an `OFFICIAL` Stroom event
- **AND** querying Gaffer across `SharesLotWith` edges SHALL return all sibling procurement batches linked to that vendor lot in under `150 ms`
