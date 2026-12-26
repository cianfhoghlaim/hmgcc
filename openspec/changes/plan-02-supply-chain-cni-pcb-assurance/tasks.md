# Tasks: plan-02-supply-chain-cni-pcb-assurance

## 1. Connector Overmould & CNI Open-ECAD Templates

- [ ] 1.1 Add 20 permissive open-ECAD 3D `.STL` templates (USB-C, Lightning, RJ45-PoE, HDMI plugs, open BMC/router/UAV flight boards) and `50–130 kVp` benchtop X-ray profiles to `meaisinfhoghlaim/hmgcc_poc/`.

## 2. Cross-Modal X-Ray + CyberChef Descriptor Reconciliation

- [ ] 2.1 Extend `agents/tools/hmgcc_integrations.py` and `baml_src/oss_governance.baml` to reconcile X-ray-detected physical die/antenna counts against offline CyberChef USB/EDID/TLV descriptor inspections (`requires_hitl_confirmation=True`).

## 3. Gaffer Multi-Hop Lot-Contagion & Bailo Hardware Certificates

- [ ] 3.1 Wire 4-hop `SourcedFrom` / `SharesLotWith` contagion queries into `bonneagar/stacks/gaffer/` and `GafferTopologyView.tsx` (`< 150 ms` across `100k` elements) and emit signed Bailo v2 batch assurance bundles.
