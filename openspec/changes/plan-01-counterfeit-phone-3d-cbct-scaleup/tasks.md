# Tasks: plan-01-counterfeit-phone-3d-cbct-scaleup

## 1. 50-Model Automated FCC KDB 726920 & 3D `.STL` Pipeline

- [ ] 1.1 Implement post-180-day FCC Equipment Authorization Internal Photo geometric harvester in `dlt_sources/hardware_forensics/` covering 50+ OEM and 5-ODM smartphone/tablet families (`deliverable_to_hmgcc=True`).
- [ ] 1.2 Generate `100,000+` multi-angle 2D dual-energy `.HIF` and 3D cone-beam CT `.DCS` volumes via `gVirtualXRay` + `TIGRE` into `LanceDB v2.2` (Blob V2).

## 2. Real-Time 3D Voxel Segmenter & Vision GRPO Fine-Tuning

- [ ] 2.1 Export TensorRT 3D/2.5D macro-assembly segmentation + Gaffer topological diff pipeline achieving `< 40 ms` GPU verification latency.
- [ ] 2.2 Run Unsloth Vision GRPO entailment fine-tuning on local Apache-2.0 Gemma 4 (`ECE < 0.025`, `0%` ungrounded anomaly text).

## 3. UK Border Force / Freight Hub Shadow-Mode Trial (`TRL 7 → TRL 8`)

- [ ] 3.1 Embed `roxel` WebGPU 3D `.DCS` volume slicing in `web/apps/hmgcc-console/src/views/XRayForensicsView.tsx` and execute 10,000-parcel inline shadow trial (`< 250 ms/parcel`, `>= 91%` accuracy).
