## Raced interval per instance

`U*`: a lower checked upper endpoint than the suite's default al-fast run: a larger al-fast run (runs/al-race/upper-rows.jsonl) or, for the perturbed symmetric states, the transported preparation of al-lower Statement 13 (runs/al-race/transport.jsonl). `U†`: from al-fast round 2 with the adaptive number of atoms, capped at 10 minutes (runs/al-race/upper-adaptive.jsonl). `U§`: from the ensemble rerun for the first review and kept in runs/al-race/replay/ (random-d5-r16 and random-d10-r16: rerun, not kept). `U‡`: the prover's twirled preparation for a pure state with white noise (nodes/al-copies.md, after Statement 9). shared-d20-r400 takes U from the coder's stored 59-minute run, checked here (runs/al-race/check_shared.py).


### d = 3

| Instance | Rank | L | U | Exact | Gap | Grade | L from | Best floor (family) |
|---|---:|---:|---:|---:|---:|:-:|---|---|
| iso_rot-d3-t0.1 | 9 | 0.0485 | 0.0486 | 0.0486 | 0.0000 | gold | caf | 0.0000 (topk_2) |
| iso_rot-d3-t0.5 | 9 | 0.6143 | 0.6144 | 0.6144 | 0.0000 | gold | caf | 0.0000 (topk_2) |
| iso_rot-d3-t0.9 | 9 | 1.3849 | 1.3850 | 1.3850 | 0.0000 | gold | caf | 0.0000 (topk_2) |
| werner_rot-d3-f-0.2 | 9 | 0.0814 | 0.0815 | 0.0815 | 0.0000 | gold | frame_werner | 0.0000 (topk_2) |
| werner_rot-d3-f-0.6 | 9 | 0.4689 | 0.4690 | 0.4690 | 0.0000 | gold | frame_werner | 0.0000 (topk_2) |
| werner_rot-d3-f-1.0 | 3 | 0.9999 | 1.0001 | 1.0000 | 0.0000 | gold | frame_werner | 0.0000 (topk_2) |
| iso_pert-d3-e0.001 | 9 | 0.6120 | 0.6121 | – | 0.0000 | gold | caf | 0.0000 (topk_2) |
| werner_pert-d3-e0.001 | 9 | 0.4671 | 0.4672 | – | 0.0000 | gold | frame_werner | 0.0000 (topk_2) |
| iso_pert-d3-e0.01 | 9 | 0.5916 | 0.5919 | – | 0.0002 | gold | caf | 0.0000 (topk_2) |
| werner_pert-d3-e0.01 | 9 | 0.4483 | 0.4485 | – | 0.0000 | gold | frame_werner | 0.0000 (topk_2) |
| iso_pert-d3-e0.1 | 9 | 0.3924 | 0.3994 | – | 0.0069 | gold | caf | 0.0000 (topk_2) |
| werner_pert-d3-e0.1 | 9 | 0.2988 | 0.3025 | – | 0.0036 | gold | frame_werner | 0.0000 (topk_2) |
| random-d3-r2 | 2 | 0.8403 | 0.8405§ | – | 0.0001 | gold | chart_bnb | 0.0000 (topk_2) |
| random-d3-r4 | 4 | 0.5090 | 0.5185 | – | 0.0094 | gold | chart_bnb (1200 s) | 0.0000 (topk_2) |
| random-d3-r8 | 8 | 0.0467 | 0.1373 | – | 0.0906 | silver | frame_werner | 0.0000 (topk_2) |
| random-d3-r9 | 9 | 0.0142 | 0.0477 | – | 0.0335 | gold | log_product | 0.0000 (topk_2) |
| blocks-d3-a | 5 | 0.2344 | 0.2345 | 0.2345 | 0.0000 | gold | locc_blocks | 0.0000 (topk_2) |
| filtered-d3-s0.3 | 9 | 0.5024 | 0.5448 | – | 0.0423 | gold | caf | -0.0000 (topk_2) |
| filtered-d3-s1.0 | 9 | 0.1081 | 0.1578 | – | 0.0496 | gold | caf | 0.0000 (topk_2) |
| ppt-d3 | 4 | 0.2068 | 0.2138 | – | 0.0068 | gold | moment_floor | 0.0000 (topk_2) |
| noise-d3-p0.2 | 9 | 0.0000 | 0.0001‡ | – | 0.0000 | gold | zero | -0.0000 (topk_2) |
| noise-d3-p0.5 | 9 | 0.1200 | 0.2070 | – | 0.0869 | silver | frame_werner | 0.0000 (topk_2) |
| noise-d3-p0.9 | 9 | 0.7218 | 0.7515 | – | 0.0296 | gold | rankone | -0.0000 (topk_2) |
| thermal-d3-b0.5 | 9 | 0.0015 | 0.0062 | – | 0.0046 | gold | filter_caf | 0.0000 (topk_2) |
| thermal-d3-b2.0 | 9 | 0.2531 | 0.2613 | – | 0.0081 | gold | frame_werner+ | 0.0000 (topk_2) |
| thermal-d3-b8.0 | 5 | 0.9542 | 0.9582 | – | 0.0039 | gold | cond | 0.0000 (topk_2) |

### d = 5

| Instance | Rank | L | U | Exact | Gap | Grade | L from | Best floor (family) |
|---|---:|---:|---:|---:|---:|:-:|---|---|
| iso_rot-d5-t0.1 | 25 | 0.0903 | 0.0904 | 0.0903 | 0.0000 | gold | caf | 0.0000 (topk_4) |
| iso_rot-d5-t0.5 | 25 | 0.9894 | 0.9895 | 0.9895 | 0.0000 | gold | caf | 0.0000 (topk_4) |
| iso_rot-d5-t0.9 | 25 | 2.0552 | 2.0553 | 2.0553 | 0.0000 | gold | caf | 0.0000 (topk_4) |
| werner_rot-d5-f-0.2 | 25 | 0.0814 | 0.0815 | 0.0815 | 0.0000 | gold | frame_werner | 0.0000 (topk_4) |
| werner_rot-d5-f-0.6 | 25 | 0.4689 | 0.4690 | 0.4690 | 0.0000 | gold | frame_werner | 0.0000 (topk_4) |
| werner_rot-d5-f-1.0 | 10 | 0.9999 | 1.0001 | 1.0000 | 0.0000 | gold | frame_werner | 0.0000 (topk_4) |
| iso_pert-d5-e0.001 | 25 | 0.9866 | 0.9867 | – | 0.0000 | gold | caf | 0.0000 (topk_4) |
| werner_pert-d5-e0.001 | 25 | 0.4671 | 0.4672 | – | 0.0000 | gold | frame_werner | 0.0000 (topk_4) |
| iso_pert-d5-e0.01 | 25 | 0.9617 | 0.9620 | – | 0.0002 | gold | caf | 0.0000 (topk_4) |
| werner_pert-d5-e0.01 | 25 | 0.4524 | 0.4525 | – | 0.0000 | gold | frame_werner | 0.0000 (topk_4) |
| iso_pert-d5-e0.1 | 25 | 0.7193 | 0.7337 | – | 0.0143 | gold | caf | 0.0000 (topk_4) |
| werner_pert-d5-e0.1 | 25 | 0.3064 | 0.3088 | – | 0.0023 | gold | frame_werner+ | 0.0000 (topk_4) |
| random-d5-r2 | 2 | 1.4436 | 1.4438 | – | 0.0001 | gold | chart_bnb | 0.0000 (topk_4) |
| random-d5-r4 | 4 | 1.3344 | 1.3595 | – | 0.0250 | gold | moment_floor | 0.0000 (topk_4) |
| random-d5-r8 | 8 | 0.8752 | 0.9626* | – | 0.0873 | silver | copies_floor | 0.0000 (topk_4) |
| random-d5-r16 | 16 | 0.2404 | 0.4793* | – | 0.2388 | – | copies_floor | 0.0000 (topk_4) |
| random-d5-r25 | 25 | 0.0295 | 0.1256* | – | 0.0960 | silver | log_product | 0.0000 (topk_4) |
| blocks-d5-a | 13 | 0.5954 | 0.5955 | 0.5955 | 0.0000 | gold | locc_blocks | 0.0000 (topk_4) |
| blocks-d5-b | 9 | 0.5326 | 0.5327 | 0.5326 | 0.0000 | gold | locc_blocks | 0.0000 (topk_4) |
| filtered-d5-s0.3 | 25 | 0.8314 | 0.8833 | – | 0.0518 | silver | rankone | 0.0000 (topk_4) |
| filtered-d5-s1.0 | 25 | 0.3189 | 0.4826 | – | 0.1636 | silver | caf | 0.0000 (topk_4) |
| ppt-d5 | 4 | 0.2085 | 0.2138 | – | 0.0052 | gold | moment_floor | 0.0000 (topk_4) |
| noise-d5-p0.2 | 25 | 0.0252 | 0.0663 | – | 0.0411 | gold | log_product | 0.0000 (topk_4) |
| noise-d5-p0.5 | 25 | 0.4906 | 0.5859 | – | 0.0951 | silver | rankone | 0.0000 (topk_4) |
| noise-d5-p0.9 | 25 | 1.2896 | 1.3978 | – | 0.1081 | silver | rankone | 0.0000 (topk_4) |
| thermal-d5-b0.5 | 25 | 0.0077 | 0.0236 | – | 0.0158 | gold | log_product | 0.0000 (topk_4) |
| thermal-d5-b2.0 | 25 | 0.2827 | 0.5109 | – | 0.2282 | – | rankone | 0.0000 (topk_4) |
| thermal-d5-b8.0 | 17 | 0.5820 | 0.7188 | – | 0.1366 | silver | rankone | 0.0000 (topk_4) |

### d = 10

| Instance | Rank | L | U | Exact | Gap | Grade | L from | Best floor (family) |
|---|---:|---:|---:|---:|---:|:-:|---|---|
| iso_rot-d10-t0.1 | 100 | 0.1746 | 0.1747 | 0.1747 | 0.0000 | gold | caf | 0.0000 (topk_4) |
| iso_rot-d10-t0.5 | 100 | 1.5388 | 1.5389 | 1.5388 | 0.0000 | gold | caf | 0.0000 (topk_4) |
| iso_rot-d10-t0.9 | 100 | 2.9653 | 2.9655 | 2.9653 | 0.0001 | gold | caf | 0.0000 (topk_4) |
| werner_rot-d10-f-0.2 | 100 | 0.0814 | 0.0851 | 0.0815 | 0.0036 | gold | frame_werner | 0.0000 (topk_4) |
| werner_rot-d10-f-0.6 | 100 | 0.4689 | 0.4712 | 0.4690 | 0.0021 | gold | frame_werner+ | 0.0000 (topk_4) |
| werner_rot-d10-f-1.0 | 45 | 0.9999 | 1.0001 | 1.0000 | 0.0000 | gold | frame_werner | 0.0000 (topk_4) |
| iso_pert-d10-e0.001 | 100 | 1.5356 | 1.5357 | – | 0.0000 | gold | caf | 0.0000 (topk_4) |
| werner_pert-d10-e0.001 | 100 | 0.4673 | 0.4690 | – | 0.0016 | gold | frame_werner+ | 0.0000 (topk_4) |
| iso_pert-d10-e0.01 | 100 | 1.5066 | 1.5071 | – | 0.0004 | gold | caf | 0.0000 (topk_4) |
| werner_pert-d10-e0.01 | 100 | 0.4529 | 0.4548 | – | 0.0018 | gold | frame_werner | 0.0000 (topk_4) |
| iso_pert-d10-e0.1 | 100 | 1.2187 | 1.2424 | – | 0.0236 | gold | caf | 0.0014 (topk_4) |
| werner_pert-d10-e0.1 | 100 | 0.3133 | 0.3204 | – | 0.0069 | gold | frame_werner | 0.0000 (topk_4) |
| random-d10-r2 | 2 | 2.4922 | 2.4927 | – | 0.0003 | gold | chart_bnb | 0.0013 (tau_quad[4]) |
| random-d10-r4 | 4 | 2.3736 | 2.4019 | – | 0.0282 | gold | moment_floor | 0.0012 (tau_quad[16]) |
| random-d10-r8 | 8 | 2.2046 | 2.2853 | – | 0.0805 | silver | copies_floor | 0.0273 (topk_4) |
| random-d10-r16 | 16 | 1.7256 | 2.0019§ | – | 0.2762 | – | copies_floor | 0.0208 (topk_4) |
| random-d10-r32 | 32 | 0.6970 | 1.5478* | – | 0.8507 | – | copies_floor | 0.0110 (topk_4) |
| random-d10-r64 | 64 | 0.1236 | 0.8298* | – | 0.7061 | – | log_product | 0.0050 (topk_4) |
| random-d10-r100 | 100 | 0.0364 | 0.2907* | – | 0.2542 | – | log_product | 0.0018 (topk_4) |
| blocks-d10-a | 50 | 0.9885 | 0.9886 | 0.9886 | 0.0000 | gold | locc_blocks | 0.0000 (topk_4) |
| blocks-d10-b | 38 | 1.2776 | 1.2777 | 1.2777 | 0.0000 | gold | locc_blocks | 0.0000 (topk_4) |
| filtered-d10-s0.3 | 100 | 1.3947 | 1.4379 | – | 0.0431 | gold | rankone | 0.0141 (topk_4) |
| filtered-d10-s1.0 | 100 | 0.9996 | 1.1158 | – | 0.1160 | silver | rankone | 0.0126 (topk_4) |
| ppt-d10 | 12 | 0.2068 | 0.2138 | – | 0.0068 | gold | locc_blocks | 0.0000 (topk_4) |
| noise-d10-p0.2 | 100 | 0.1427 | 0.2716 | – | 0.1288 | silver | rankone | 0.0009 (topk_4) |
| noise-d10-p0.5 | 100 | 1.0128 | 1.1219 | – | 0.1090 | silver | rankone | 0.0119 (topk_4) |
| noise-d10-p0.9 | 100 | 2.2790 | 2.3159 | – | 0.0367 | gold | rankone | 0.0381 (topk_4) |
| thermal-d10-b0.5 | 100 | 0.0122 | 0.0438 | – | 0.0316 | gold | log_product | 0.0000 (topk_4) |
| thermal-d10-b2.0 | 100 | 0.3580 | 0.6979 | – | 0.3398 | – | log_product | 0.0006 (topk_4) |
| thermal-d10-b8.0 | 37 | 0.8860 | 0.9332 | – | 0.0471 | gold | rankone | 0.0021 (topk_4) |

### d = 20

| Instance | Rank | L | U | Exact | Gap | Grade | L from | Best floor (family) |
|---|---:|---:|---:|---:|---:|:-:|---|---|
| iso_rot-d20-t0.1 | 400 | 0.2940 | 0.2941* | 0.2940 | 0.0000 | gold | frame_iso | 0.0024 (topk_4) |
| iso_rot-d20-t0.5 | 400 | 2.0799 | 2.0800* | 2.0800 | 0.0000 | gold | frame_iso | 0.0027 (topk_4) |
| iso_rot-d20-t0.9 | 400 | 3.8735 | 3.8736* | 3.8735 | 0.0000 | gold | frame_iso | 0.0015 (topk_4) |
| werner_rot-d20-f-0.2 | 400 | 0.0814 | 0.0815* | 0.0815 | 0.0000 | gold | frame_werner | 0.0000 (topk_4) |
| werner_rot-d20-f-0.6 | 400 | 0.4689 | 0.4690* | 0.4690 | 0.0000 | gold | frame_werner+ | 0.0000 (topk_4) |
| werner_rot-d20-f-1.0 | 190 | 0.9999 | 1.0001§ | 1.0000 | 0.0001 | gold | frame_werner | 0.0001 (topk_4) |
| iso_pert-d20-e0.001 | 400 | 2.0762 | 2.0763* | – | 0.0000 | gold | caf | 0.0026 (topk_4) |
| werner_pert-d20-e0.001 | 400 | 0.4674 | 0.4675* | – | 0.0000 | gold | frame_werner | 0.0000 (topk_4) |
| iso_pert-d20-e0.01 | 400 | 2.0425 | 2.0434* | – | 0.0008 | gold | caf | 0.0027 (topk_4) |
| werner_pert-d20-e0.01 | 400 | 0.4535 | 0.4553§ | – | 0.0018 | gold | frame_werner | 0.0000 (topk_4) |
| iso_pert-d20-e0.1 | 400 | 1.7062 | 1.7605§ | – | 0.0541 | silver | caf | 0.0048 (topk_4) |
| werner_pert-d20-e0.1 | 400 | 0.3215 | 0.3705§ | – | 0.0489 | gold | frame_werner | 0.0006 (topk_4) |
| random-d20-r2 | 2 | 3.6045 | 3.6051§ | – | 0.0006 | gold | chart_bnb | 0.0011 (tau_quad[4]) |
| random-d20-r4 | 4 | 3.4807 | 3.5029 | – | 0.0220 | gold | moment_floor | 0.0012 (tau_quad[16]) |
| random-d20-r8 | 8 | 3.3700 | 3.4316§ | – | 0.0615 | gold | copies_floor (stored) | 0.0402 (tau_quad[16]) |
| random-d20-r16 | 16 | 3.0808 | 3.3165§ | – | 0.2356 | silver | copies_floor (stored) | 0.1096 (topk_4) |
| random-d20-r32 | 32 | 2.3808 | 3.1178† | – | 0.7369 | – | cubic_floor | 0.0344 (tau_quad[64]) |
| random-d20-r64 | 64 | 1.3168 | 2.7851† | – | 1.4682 | – | copies_floor | 0.0786 (topk_4) |
| random-d20-r400 | 400 | 0.0381 | 0.5616* | – | 0.5234 | – | log_product | 0.0120 (topk_4) |
| blocks-d20-a | 200 | 1.3086 | 1.3093§ | 1.3087 | 0.0005 | gold | locc_blocks | 0.0001 (topk_4) |
| blocks-d20-b | 150 | 2.0122 | 2.0126§ | 2.0122 | 0.0003 | gold | locc_blocks | 0.0002 (topk_4) |
| filtered-d20-s0.3 | 400 | 1.9306 | 1.9764† | – | 0.0457 | gold | rankone | 0.0381 (topk_4) |
| filtered-d20-s1.0 | 400 | 1.4977 | 1.6039 | – | 0.1061 | silver | rankone | 0.0402 (topk_4) |
| ppt-d20 | 24 | 0.2068 | 0.2138§ | – | 0.0068 | gold | locc_blocks | 0.0000 (topk_4) |
| noise-d20-p0.2 | 400 | 0.4339 | 0.5517§ | – | 0.1177 | silver | rankone | 0.0128 (topk_4) |
| noise-d20-p0.5 | 400 | 1.6113 | 1.6931† | – | 0.0817 | silver | rankone | 0.0492 (topk_4) |
| noise-d20-p0.9 | 400 | 3.1559 | 3.1927† | – | 0.0367 | gold | rankone | 0.0921 (topk_4) |
| thermal-d20-b0.5 | 400 | 0.0071 | 0.0493 | – | 0.0422 | gold | log_product | 0.0001 (topk_4) |
| thermal-d20-b2.0 | 400 | 0.3888 | 0.7973 | – | 0.4084 | – | log_product | 0.0026 (topk_4) |
| thermal-d20-b8.0 | 124 | 0.9507 | 1.4299† | – | 0.4791 | – | rankone | 0.0122 (tau_quad[64]) |
| shared-d20-r400 | 400 | 0.0368 | 0.5575 | – | 0.5205 | – | log_product | – |

## The al-copies members in the race (validated in double precision)

Per instance where a member ran: its proved value and seconds; the copies floor's degree, copies, node rule and loss at the atoms. Members stop once the instance is gold. On random-d20-r8 and -r16 the value is that of the stored field, the other entries are those of the race.

| Instance | Rank | U | copies_floor | degree / N / nodes | atom loss | s | cubic_floor | s | rankone | s |
|---|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|
| random-d3-r8 | 8 | 0.1373 | 0.0000 | 6 / 8 / propose | 0.0168 | 47 | – | 0 | 0.0000 | 1 |
| noise-d3-p0.5 | 9 | 0.2070 | 0.0000 | 6 / 7 / propose | 0.0055 | 96 | – | 0 | 0.0000 | 1 |
| noise-d3-p0.9 | 9 | 0.7515 | 0.0000 | 6 / 7 / propose | 0.0304 | 104 | – | 0 | 0.7218 | 10 |
| random-d5-r8 | 8 | 0.9626 | 0.8752 | 6 / 8 / propose | 0.0395 | 65 | – | 0 | 0.0000 | 1 |
| random-d5-r16 | 16 | 0.4793 | 0.2404 | 4 / 5 / propose | 0.0808 | 281 | – | 0 | 0.0000 | 1 |
| random-d5-r25 | 25 | 0.1256 | 0.0000 | 2 / 3 / quadrature | 0.0821 | 4 | 0.0000 | 0 | 0.0000 | 1 |
| filtered-d5-s0.3 | 25 | 0.8833 | 0.0000 | 2 / None / quadrature | 0.4321 | 0 | 0.0000 | 0 | 0.8314 | 9 |
| filtered-d5-s1.0 | 25 | 0.4826 | 0.0000 | 2 / None / quadrature | 0.2621 | 0 | 0.0000 | 0 | 0.3186 | 9 |
| noise-d5-p0.5 | 25 | 0.5859 | 0.0000 | 2 / None / quadrature | 0.2693 | 0 | 0.0000 | 0 | 0.4906 | 14 |
| noise-d5-p0.9 | 25 | 1.3978 | 0.0000 | 2 / None / quadrature | 0.3138 | 0 | 0.0000 | 0 | 1.2896 | 9 |
| thermal-d5-b2.0 | 25 | 0.5109 | 0.0000 | 2 / None / quadrature | 0.2329 | 0 | 0.0000 | 0 | 0.2827 | 11 |
| thermal-d5-b8.0 | 17 | 0.7188 | 0.0000 | 2 / None / quadrature | 0.3108 | 0 | 0.0000 | 0 | 0.5820 | 17 |
| random-d10-r8 | 8 | 2.2853 | 2.2046 | 6 / 8 / propose | 0.0381 | 90 | – | 0 | 0.0000 | 8 |
| random-d10-r16 | 16 | 2.0019 | 1.7256 | 4 / 5 / propose | 0.1087 | 210 | – | 0 | 0.0000 | 5 |
| random-d10-r32 | 32 | 1.5478 | 0.6970 | 2 / 3 / quadrature | 0.4789 | 29 | 0.0000 | 0 | 0.0000 | 2 |
| random-d10-r64 | 64 | 0.8298 | 0.0000 | 2 / 2 / quadrature | 0.4311 | 21 | – | 0 | 0.0000 | 5 |
| random-d10-r100 | 100 | 0.2907 | – | – | – | 0 | – | 0 | 0.0000 | 6 |
| filtered-d10-s0.3 | 100 | 1.4379 | – | – | – | 0 | – | 0 | 1.3947 | 23 |
| filtered-d10-s1.0 | 100 | 1.1158 | – | – | – | 0 | – | 0 | 0.9996 | 39 |
| noise-d10-p0.2 | 100 | 0.2716 | – | – | – | 0 | – | 0 | 0.1427 | 22 |
| noise-d10-p0.5 | 100 | 1.1219 | – | – | – | 0 | – | 0 | 1.0128 | 22 |
| noise-d10-p0.9 | 100 | 2.3159 | – | – | – | 0 | – | 0 | 2.2790 | 21 |
| thermal-d10-b2.0 | 100 | 0.6979 | – | – | – | 0 | – | 0 | 0.0000 | 3 |
| thermal-d10-b8.0 | 37 | 0.9332 | 0.0000 | 2 / None / quadrature | 0.4186 | 0 | 0.0000 | 0 | 0.8860 | 33 |
| iso_pert-d20-e0.1 | 400 | 1.7605 | – | – | – | 0 | – | 0 | 1.7043 | 67 |
| werner_pert-d20-e0.1 | 400 | 0.3705 | – | – | – | 0 | – | 0 | 0.0000 | 11 |
| random-d20-r8 | 8 | 3.4316 | 3.3700 | 6 / 8 / propose | 0.0364 | 92 | – | 0 | – | 0 |
| random-d20-r16 | 16 | 3.3165 | 3.0808 | 4 / 5 / propose | 0.1081 | 269 | – | 0 | 0.0000 | 9 |
| random-d20-r32 | 32 | 3.1178 | 2.2839 | – | – | 43 | 2.3808 | 77 | 0.0000 | 8 |
| random-d20-r64 | 64 | 2.7851 | 1.3168 | 2 / 2 / quadrature | 0.5289 | 9 | – | 0 | 0.0000 | 6 |
| random-d20-r400 | 400 | 0.5616 | – | – | – | 0 | – | 0 | 0.0000 | 10 |
| filtered-d20-s0.3 | 400 | 1.9764 | – | – | – | 0 | – | 0 | 1.9306 | 82 |
| filtered-d20-s1.0 | 400 | 1.6039 | – | – | – | 0 | – | 0 | 1.4977 | 72 |
| noise-d20-p0.2 | 400 | 0.5517 | – | – | – | 0 | – | 0 | 0.4339 | 82 |
| noise-d20-p0.5 | 400 | 1.6931 | – | – | – | 0 | – | 0 | 1.6113 | 89 |
| noise-d20-p0.9 | 400 | 3.1927 | – | – | – | 0 | – | 0 | 3.1559 | 77 |
| thermal-d20-b2.0 | 400 | 0.7973 | – | – | – | 0 | – | 0 | 0.0000 | 9 |
| thermal-d20-b8.0 | 124 | 1.4299 | – | – | – | 0 | – | 0 | 0.9507 | 42 |
| shared-d20-r400 | 400 | 0.5575 | – | – | – | 0 | – | 0 | 0.0000 | 6 |

## Upper endpoints recomputed with al-fast round 2 (adaptive atoms, 10-minute cap)

| Instance | Rank | U before | U adaptive (checked) | Atoms | Seconds | Used |
|---|---:|---:|---:|---:|---:|:-:|
| random-d20-r32 | 32 | 3.1341 | 3.1178 | 480 | 22 | yes |
| random-d20-r64 | 64 | 2.8257 | 2.7851 | 988 | 46 | yes |
| noise-d20-p0.9 | 400 | 3.1936 | 3.1927 | 801 | 214 | yes |
| noise-d20-p0.5 | 400 | 1.7026 | 1.6931 | 801 | 220 | yes |
| noise-d20-p0.2 | 400 | 0.5517 | 0.5520 | 800 | 192 | no |
| thermal-d20-b2.0 | 400 | 0.7973 | 0.8007 | 801 | 240 | no |
| thermal-d20-b8.0 | 120 | 1.4300 | 1.4299 | 481 | 43 | yes |
| filtered-d20-s0.3 | 400 | 1.9844 | 1.9764 | 800 | 186 | yes |
| filtered-d20-s1.0 | 400 | 1.6039 | 1.6179 | 801 | 212 | no |

## Logarithmic product test against its ceiling (random, noise, thermal)

Ceiling: the prover's explicit D(rho || (1-p) rho + p I/n) >= the PPT relative entropy >= every value of the family T = I - Y^Gamma (reviews/al-lower-F.md).

| Instance | log_product (ours, optimised Y) | prover_roof | Ceiling | U |
|---|---:|---:|---:|---:|
| random-d3-r2 | 0.5609 | 0.6260 | 1.2668 | 0.8405 |
| random-d3-r4 | 0.2233 | 0.2294 | 0.6509 | 0.5185 |
| random-d3-r8 | 0.0458 | 0.0458 | 0.1658 | 0.1373 |
| random-d3-r9 | 0.0142 | 0.0142 | 0.0872 | 0.0477 |
| noise-d3-p0.2 | 0.0000 | – | 0.0001 | 0.0001 |
| noise-d3-p0.5 | 0.1010 | 0.1200 | 0.2098 | 0.2070 |
| noise-d3-p0.9 | 0.5134 | 0.6253 | 1.2090 | 0.7515 |
| thermal-d3-b0.5 | 0.0015 | 0.0015 | 0.0086 | 0.0062 |
| thermal-d3-b2.0 | 0.2432 | 0.2531 | 1.2042 | 0.2613 |
| thermal-d3-b8.0 | 0.9542 | 0.9542 | 1.6951 | 0.9582 |
| random-d5-r2 | 1.1006 | 1.1006 | 2.2035 | 1.4438 |
| random-d5-r4 | 0.7664 | 0.7068 | 1.5738 | 1.3595 |
| random-d5-r8 | 0.3536 | 0.3329 | 0.9704 | 0.9626 |
| random-d5-r16 | 0.1201 | 0.1200 | 0.4066 | 0.4793 |
| random-d5-r25 | 0.0295 | 0.0295 | 0.1580 | 0.1256 |
| noise-d5-p0.2 | 0.0252 | 0.0252 | 0.0596 | 0.0663 |
| noise-d5-p0.5 | 0.3227 | 0.4082 | 0.6188 | 0.5859 |
| noise-d5-p0.9 | 1.0694 | 1.1797 | 2.2392 | 1.3978 |
| thermal-d5-b0.5 | 0.0077 | 0.0077 | 0.0856 | 0.0236 |
| thermal-d5-b2.0 | 0.2566 | 0.2540 | 1.6848 | 0.5109 |
| thermal-d5-b8.0 | 0.5351 | 0.5351 | 2.3639 | 0.7188 |
| random-d10-r2 | 1.9165 | 1.9165 | 3.8649 | 2.4927 |
| random-d10-r4 | 1.4627 | 1.3128 | 2.9653 | 2.4019 |
| random-d10-r8 | 1.1185 | 0.9940 | 2.2716 | 2.2853 |
| random-d10-r16 | 0.7629 | 0.6982 | 1.6388 | 2.0019 |
| random-d10-r32 | 0.4045 | 0.3793 | 0.9748 | 1.5478 |
| random-d10-r64 | 0.1236 | 0.1236 | 0.4593 | 0.8298 |
| random-d10-r100 | 0.0364 | 0.0364 | 0.2158 | 0.2907 |
| noise-d10-p0.2 | 0.1203 | 0.1203 | 0.2484 | 0.2716 |
| noise-d10-p0.5 | 0.7219 | 0.7962 | 1.2614 | 1.1219 |
| noise-d10-p0.9 | 1.9122 | 1.9484 | 3.4863 | 2.3159 |
| thermal-d10-b0.5 | 0.0122 | 0.0122 | 0.1332 | 0.0438 |
| thermal-d10-b2.0 | 0.3580 | 0.3288 | 2.4183 | 0.6979 |
| thermal-d10-b8.0 | 0.8237 | 0.8237 | 4.3557 | 0.9332 |
| random-d20-r2 | 2.9985 | 2.9985 | 4.9194 | 3.6051 |
| random-d20-r4 | 2.1594 | 2.1291 | 4.3011 | 3.5029 |
| random-d20-r8 | 1.2398 | 1.7964 | 3.5736 | 3.4316 |
| random-d20-r16 | 1.4745 | 1.4318 | 2.9011 | 3.3165 |
| random-d20-r32 | 1.0968 | 1.0511 | 2.2635 | 3.1178 |
| random-d20-r64 | 0.7466 | 0.6974 | 1.6231 | 2.7851 |
| random-d20-r400 | 0.0381 | 0.0381 | 0.2193 | 0.5616 |
| noise-d20-p0.2 | 0.2641 | 0.3223 | 0.4666 | 0.5517 |
| noise-d20-p0.5 | 1.1563 | 1.3188 | 1.9114 | 1.6931 |
| noise-d20-p0.9 | 2.7064 | 2.5854 | 4.7282 | 3.1927 |
| thermal-d20-b0.5 | 0.0071 | 0.0071 | 0.1622 | 0.0493 |
| thermal-d20-b2.0 | 0.3888 | 0.3236 | 2.8425 | 0.7973 |
| thermal-d20-b8.0 | 0.8921 | 0.8215 | 5.7580 | 1.4299 |

## Gold and silver counts

| d | Instances | Gold | Silver or better | Violations | Gold with `L = 0` | Silver or better with `L = 0` | Gold without al-copies | Silver or better without al-copies |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 26 | 24 | 26 | 0 | 4 | 7 | 23 | 26 |
| 5 | 28 | 19 | 26 | 0 | 1 | 5 | 19 | 25 |
| 10 | 30 | 21 | 25 | 0 | 1 | 3 | 18 | 22 |
| 20 | 31 | 20 | 25 | 0 | 1 | 2 | 17 | 20 |

## What the counts rest on

d = 3. Gold with L = 0: iso_rot-d3-t0.1, random-d3-r9, noise-d3-p0.2, thermal-d3-b0.5. Silver only, with L = 0: werner_rot-d3-f-0.2, random-d3-r8, filtered-d3-s1.0. Grade lower without al-copies: noise-d3-p0.9.

d = 5. Gold with L = 0: thermal-d5-b0.5. Silver only, with L = 0: iso_rot-d5-t0.1, werner_rot-d5-f-0.2, random-d5-r25, noise-d5-p0.2. Grade lower without al-copies: noise-d5-p0.9.

d = 10. Gold with L = 0: thermal-d10-b0.5. Silver only, with L = 0: iso_rot-d10-t0.1, werner_rot-d10-f-0.2. Grade lower without al-copies: filtered-d10-s0.3, filtered-d10-s1.0, noise-d10-p0.5, noise-d10-p0.9, thermal-d10-b8.0.

d = 20. Gold with L = 0: thermal-d20-b0.5. Silver only, with L = 0: werner_rot-d20-f-0.2. Grade lower without al-copies: random-d20-r8, random-d20-r16, filtered-d20-s0.3, filtered-d20-s1.0, noise-d20-p0.2, noise-d20-p0.5, noise-d20-p0.9.

## Replay of the gold and silver rows at d = 20

| Instance | Replayed L | Replayed U | Grade | Table L minus replayed L | Replayed U minus table U | Upper end | Certificate | Seconds | kB |
|---|---:|---:|:-:|---:|---:|---|---|---:|---:|
| iso_rot-d20-t0.1 | 0.29400 | 0.29403 | gold | 0 | 0 | symmetric state itself | frame_iso | 0 | 13 |
| iso_rot-d20-t0.5 | 2.07995 | 2.07997 | gold | 0 | 0 | symmetric state itself | frame_iso | 0 | 13 |
| iso_rot-d20-t0.9 | 3.87353 | 3.87354 | gold | 0 | 0 | symmetric state itself | frame_iso | 0 | 13 |
| werner_rot-d20-f-0.2 | 0.08146 | 0.08147 | gold | 0 | 0 | symmetric state itself | frame_werner | 0 | 13 |
| werner_rot-d20-f-0.6 | 0.46899 | 0.46900 | gold | 0 | 0 | symmetric state itself | frame_werner+ | 0 | 13 |
| werner_rot-d20-f-1.0 | 0.99999 | 1.00010 | gold | 0 | 0 | 760 atoms, mean off by 5e-15 | frame_werner | 0 | 596 |
| iso_pert-d20-e0.001 | 2.07621 | 2.07624 | gold | 0 | 0 | transported template, 550 columns | caf | 3 | 7 |
| werner_pert-d20-e0.001 | 0.46744 | 0.46748 | gold | 0 | 0 | transported template, 201400 columns | frame_werner | 36 | 13 |
| iso_pert-d20-e0.01 | 2.04256 | 2.04338 | gold | 0 | 0 | transported template, 550 columns | caf | 0 | 7 |
| werner_pert-d20-e0.01 | 0.45353 | 0.45529 | gold | 0 | 0 | 801 atoms, mean off by 6e-15 | frame_werner | 0 | 802 |
| iso_pert-d20-e0.1 | 1.70629 | 1.76044 | silver | 0 | 0 | 800 atoms, mean off by 7e-15 | caf | 0 | 796 |
| werner_pert-d20-e0.1 | 0.32152 | 0.37048 | gold | 0 | 0 | 801 atoms, mean off by 6e-15 | frame_werner | 0 | 802 |
| random-d20-r2 | 3.60451 | 3.60509 | gold | 0 | 0 | 4 atoms, mean off by 3e-15 | chart_bnb | 2 | 26 |
| random-d20-r4 | 3.48076 | 3.50281 | gold | 0 | 0 | 16 atoms, mean off by 4e-15 | moment_floor | 1 | 52 |
| random-d20-r8 | 3.37008 | 3.43156 | gold | 0 | 0 | 64 atoms, mean off by 4e-15 | copies_floor | 37 | 108 |
| random-d20-r16 | 3.08082 | 3.31641 | silver | 0 | 0 | 256 atoms, mean off by 5e-15 | copies_floor | 135 | 263 |
| blocks-d20-a | 1.30868 | 1.30923 | gold | 0 | 0 | 800 atoms, mean off by 9e-15 | locc_blocks | 1 | 480 |
| blocks-d20-b | 2.01222 | 2.01251 | gold | 0 | 0 | 800 atoms, mean off by 9e-15 | locc_blocks | 1 | 356 |
| filtered-d20-s0.3 | 1.93063 | 1.97660 | gold | 0 | +0.00024 | 800 atoms, mean off by 5e-15 | rankone | 5 | 809 |
| filtered-d20-s1.0 | 1.49770 | 1.61727 | silver | +0.00004 | +0.01338 | 801 atoms, mean off by 9e-15 | rankone | 5 | 809 |
| ppt-d20 | 0.20688 | 0.21373 | gold | 0 | 0 | 96 atoms, mean off by 5e-15 | locc_blocks | 3 | 204 |
| noise-d20-p0.2 | 0.43395 | 0.55165 | silver | 0 | 0 | 801 atoms, mean off by 7e-15 | rankone | 5 | 809 |
| noise-d20-p0.5 | 1.61138 | 1.69331 | silver | 0 | +0.00021 | 800 atoms, mean off by 1e-14 | rankone | 4 | 808 |
| noise-d20-p0.9 | 3.15576 | 3.19285 | gold | +0.00021 | +0.00017 | 801 atoms, mean off by 2e-14 | rankone | 5 | 809 |
| thermal-d20-b0.5 | 0.00712 | 0.04930 | gold | 0 | +0.00002 | 801 atoms, mean off by 5e-15 | log_product | 2 | 836 |

25 rows, 9.5 MB. Graded rows without a stored file: none. Rows whose replayed grade differs from the table's: none. Also stored, for the tests: random-d3-r2, random-d3-r4.

## Pareto frontier per class and size

Each entry: member, mean value over the class instances, mean seconds. A member is listed if no other member is both faster on average and higher on average.

| Class | d | Frontier (member: mean L / mean s) |
|---|---:|---|
| blocks | 3 | locc_blocks: 0.234 / 15 |
| filtered | 3 | caf: 0.305 / 0.00023 |
| iso_pert | 3 | caf: 0.532 / 0.00014 |
| iso_rot | 3 | caf: 0.683 / 0.00015 |
| noise | 3 | caf: 0.242 / 0.00012; prover_roof: 0.248 / 0.018 |
| ppt | 3 | caf: 0.012 / 0.00017; filter_caf: 0.012 / 12; moment_floor: 0.207 / 13 |
| random | 3 | caf: 0.214 / 0.00011; prover_roof: 0.229 / 0.014; moment_floor: 0.328 / 59 |
| thermal | 3 | subspace_overlap: 0.000 / 5e-05; purity2: 0.000 / 7e-05; caf: 0.365 / 0.00012; cond: 0.399 / 0.00017; prover_roof: 0.403 / 0.014 |
| werner_pert | 3 | wootters_pairs: 0.000 / 7.5e-05; continuity: 0.000 / 8.8e-05; caf: 0.130 / 0.00016; frame_werner: 0.405 / 0.0012 |
| werner_rot | 3 | caf: 0.171 / 0.00014; frame_werner: 0.517 / 0.00079 |
| blocks | 5 | locc_blocks: 0.564 / 30 |
| filtered | 5 | caf: 0.574 / 0.00019; rankone: 0.575 / 9 |
| iso_pert | 5 | caf: 0.889 / 0.0002 |
| iso_rot | 5 | caf: 1.045 / 0.0002 |
| noise | 5 | caf: 0.535 / 0.00018; prover_roof: 0.538 / 0.041; rankone: 0.593 / 7.9 |
| ppt | 5 | caf: 0.007 / 0.00013; filter_caf: 0.007 / 2.7; moment_floor: 0.209 / 8 |
| random | 5 | caf: 0.301 / 0.00016; subspace_overlap: 0.327 / 0.00019; purity2: 0.432 / 0.00058; prover_roof: 0.458 / 0.039; log_product: 0.474 / 0.25; moment_floor: 0.720 / 81 |
| thermal | 5 | subspace_overlap: 0.000 / 0.00012; caf: 0.235 / 0.00018; prover_roof: 0.266 / 0.041; log_product: 0.267 / 0.28; rankone: 0.288 / 9.4 |
| werner_pert | 5 | wootters_bases: 0.000 / 9e-05; wootters_pairs: 0.000 / 0.0001; continuity: 0.000 / 0.00013; caf: 0.033 / 0.00017; frame_werner: 0.409 / 0.0012 |
| werner_rot | 5 | caf: 0.045 / 0.0002; frame_werner: 0.517 / 0.00077 |
| blocks | 10 | locc_blocks: 1.133 / 52 |
| filtered | 10 | cond: 0.000 / 0.00095; wootters_pairs: 0.224 / 0.0013; caf: 1.099 / 0.0023; rankone: 1.197 / 31 |
| iso_pert | 10 | wootters_pairs: 0.032 / 0.0018; continuity: 0.206 / 0.0045; caf: 1.420 / 0.0048 |
| iso_rot | 10 | cond: 0.763 / 0.0016; caf: 1.560 / 0.34 |
| noise | 10 | cond: 0.552 / 0.00058; caf: 0.953 / 0.0018; prover_roof: 0.955 / 0.16; rankone: 1.145 / 22 |
| ppt | 10 | log_product: 0.000 / 1.9; moment_floor: 0.035 / 19; locc_blocks: 0.207 / 59 |
| random | 10 | cubic_floor: 0.000 / 0.00043; cond: 0.480 / 0.0014; subspace_overlap: 0.571 / 0.0029; purity2: 0.960 / 0.34; moment_floor: 1.274 / 45 |
| thermal | 10 | cond: 0.275 / 0.00071; prover_roof: 0.388 / 0.21; log_product: 0.398 / 6.2 |
| werner_pert | 10 | cond: 0.000 / 0.0022; wootters_pairs: 0.000 / 0.0025; wootters_bases: 0.000 / 0.0025; caf: 0.005 / 0.0046; continuity: 0.030 / 0.006; frame_werner: 0.411 / 0.009; frame_werner+: 0.411 / 2.8 |
| werner_rot | 10 | wootters_bases: 0.000 / 0.0013; wootters_pairs: 0.000 / 0.0015; cond: 0.000 / 0.002; continuity: 0.183 / 0.0036; frame_werner: 0.517 / 0.0058 |
| blocks | 20 | locc_blocks: 1.660 / 61 |
| filtered | 20 | cond: 0.000 / 0.024; wootters_pairs: 0.249 / 0.038; frame_iso: 1.536 / 0.063; caf: 1.538 / 0.065; rankone: 1.714 / 77 |
| iso_pert | 20 | cond: 0.000 / 0.042; wootters_pairs: 0.049 / 0.042; caf: 1.942 / 0.094 |
| iso_rot | 20 | cond: 1.016 / 0.032; frame_iso: 2.082 / 0.072; caf: 2.082 / 2.2 |
| noise | 20 | cond: 0.804 / 0.027; frame_iso: 1.402 / 0.063; caf: 1.411 / 0.077; rankone: 1.734 / 83 |
| ppt | 20 | moment_floor: 0.000 / 0.44; log_product: 0.000 / 59; locc_blocks: 0.207 / 1.1e+02 |
| random | 20 | cond: 0.955 / 0.027; subspace_overlap: 1.273 / 0.069; purity2: 2.129 / 0.53; moment_floor: 2.160 / 63 |
| shared | 20 | wootters_pairs: 0.000 / 0.011; cond: 0.000 / 0.016; wootters_bases: 0.000 / 0.018; caf: 0.005 / 0.037; prover_roof: 0.037 / 2.4; log_product: 0.037 / 6.6 |
| thermal | 20 | cond: 0.275 / 0.023; prover_roof: 0.384 / 4.7; log_product: 0.429 / 93 |
| werner_pert | 20 | wootters_bases: 0.000 / 0.024; cond: 0.000 / 0.037; wootters_pairs: 0.000 / 0.039; frame_werner+: 0.307 / 0.066; frame_werner: 0.414 / 0.084 |
| werner_rot | 20 | subspace_overlap: 0.333 / 0.029; frame_werner+: 0.517 / 0.076; frame_werner: 0.517 / 0.097 |

## Loss at the atoms (floors), mean over each class

| Class | d | neglog_q | line_q | smin_q | tau_quad | tau_quad[16] | tau_quad[64] | topk_1 | topk_2 | topk_4 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| blocks | 3 | 0.091 | 0.055 | 0.000 | 0.098 | 0.017 | – | 0.000 | 0.000 | – |
| filtered | 3 | 0.181 | 0.135 | 0.049 | 0.181 | 0.011 | – | 0.004 | 0.000 | – |
| iso_pert | 3 | 0.260 | 0.190 | 0.084 | 0.260 | 0.009 | – | 0.001 | 0.000 | – |
| iso_rot | 3 | 0.157 | 0.130 | 0.085 | 0.166 | 0.014 | – | 0.000 | 0.000 | – |
| noise | 3 | 0.102 | 0.066 | 0.017 | 0.106 | 0.002 | – | 0.009 | -0.000 | – |
| ppt | 3 | 0.115 | 0.082 | 0.002 | 0.116 | 0.001 | – | 0.001 | 0.000 | – |
| random | 3 | 0.133 | 0.089 | 0.025 | 0.124 | 0.010 | – | 0.009 | 0.000 | – |
| thermal | 3 | 0.133 | 0.097 | 0.046 | 0.021 | 0.001 | – | 0.015 | 0.000 | – |
| werner_pert | 3 | 0.169 | 0.105 | 0.000 | 0.170 | 0.015 | – | 0.000 | 0.000 | – |
| werner_rot | 3 | 0.078 | 0.051 | 0.000 | 0.079 | 0.020 | – | 0.000 | 0.000 | – |
| blocks | 5 | 0.139 | 0.074 | 0.000 | 0.158 | 0.036 | – | 0.000 | 0.000 | 0.000 |
| filtered | 5 | 0.338 | 0.273 | 0.182 | 0.347 | 0.217 | – | 0.015 | 0.007 | 0.000 |
| iso_pert | 5 | 0.443 | 0.360 | 0.265 | 0.444 | 0.379 | – | 0.001 | 0.000 | 0.000 |
| iso_rot | 5 | 0.216 | 0.250 | 0.132 | 0.286 | 0.213 | – | 0.000 | 0.000 | 0.000 |
| noise | 5 | 0.177 | 0.175 | 0.091 | 0.208 | 0.082 | – | 0.040 | 0.014 | 0.000 |
| ppt | 5 | 0.115 | 0.083 | 0.002 | 0.115 | 0.001 | – | 0.001 | 0.000 | 0.000 |
| random | 5 | 0.202 | 0.167 | 0.100 | 0.183 | 0.071 | – | 0.051 | 0.012 | 0.000 |
| thermal | 5 | 0.180 | 0.133 | 0.060 | 0.143 | 0.012 | – | 0.020 | 0.003 | 0.000 |
| werner_pert | 5 | 0.170 | 0.106 | 0.000 | 0.171 | 0.158 | – | 0.000 | 0.000 | 0.000 |
| werner_rot | 5 | 0.078 | 0.051 | 0.001 | 0.079 | 0.073 | – | 0.000 | 0.000 | 0.000 |
| blocks | 10 | 0.248 | 0.323 | 0.130 | 0.379 | 0.235 | 0.067 | 0.000 | 0.000 | 0.000 |
| filtered | 10 | 0.373 | 0.564 | 0.247 | 0.639 | 0.320 | 0.223 | 0.050 | 0.033 | 0.013 |
| iso_pert | 10 | 0.368 | 0.690 | 0.230 | 0.761 | 0.375 | 0.277 | 0.002 | 0.001 | 0.000 |
| iso_rot | 10 | 0.178 | 0.498 | 0.103 | 0.524 | 0.289 | 0.225 | 0.000 | 0.000 | 0.000 |
| noise | 10 | 0.206 | 0.355 | 0.138 | 0.399 | 0.182 | 0.141 | 0.073 | 0.055 | 0.017 |
| ppt | 10 | 0.115 | 0.083 | 0.002 | 0.116 | 0.032 | – | 0.001 | 0.000 | 0.000 |
| random | 10 | 0.351 | 0.332 | 0.275 | 0.324 | 0.239 | 0.184 | 0.138 | 0.069 | 0.018 |
| thermal | 10 | 0.243 | 0.190 | 0.120 | 0.173 | 0.071 | 0.034 | 0.037 | 0.014 | 0.001 |
| werner_pert | 10 | 0.173 | 0.108 | 0.002 | 0.173 | 0.173 | 0.162 | 0.001 | 0.000 | 0.000 |
| werner_rot | 10 | 0.079 | 0.052 | 0.001 | 0.080 | 0.080 | 0.074 | 0.001 | 0.000 | 0.000 |
| blocks | 20 | 0.227 | 0.610 | 0.119 | 0.653 | 0.298 | 0.245 | 0.001 | 0.000 | 0.000 |
| filtered | 20 | 0.303 | 0.942 | 0.219 | 0.991 | 0.294 | 0.277 | 0.095 | 0.073 | 0.039 |
| iso_pert | 20 | 0.261 | 1.115 | 0.161 | 1.163 | 0.366 | 0.347 | 0.006 | 0.005 | 0.003 |
| iso_rot | 20 | 0.171 | 0.831 | 0.100 | 0.853 | 0.375 | 0.357 | 0.004 | 0.003 | 0.002 |
| noise | 20 | 0.233 | 0.665 | 0.176 | 0.703 | 0.240 | 0.227 | 0.098 | 0.081 | 0.051 |
| ppt | 20 | 0.115 | 0.083 | 0.002 | 0.118 | 0.082 | – | 0.001 | 0.000 | 0.000 |
| random | 20 | 0.369 | 0.361 | 0.329 | 0.347 | 0.269 | 0.279 | 0.215 | 0.159 | 0.090 |
| thermal | 20 | 0.281 | 0.251 | 0.203 | 0.288 | 0.134 | 0.103 | 0.081 | 0.026 | 0.006 |
| werner_pert | 20 | 0.184 | 0.117 | 0.011 | 0.186 | 0.186 | 0.181 | 0.007 | 0.000 | 0.000 |
| werner_rot | 20 | 0.080 | 0.053 | 0.002 | 0.082 | 0.080 | 0.075 | 0.002 | 0.000 | 0.000 |

## Upper endpoint check

| d | Runs | Max trace distance of the rebuilt mean to the input | Max allowance added to U (bits) | Max U_recomputed - U_al-fast |
|---:|---:|---:|---:|---:|
| 3 | 26 | 1.5e-14 | 3.2e-06 | 5.6e-16 |
| 5 | 28 | 8.0e-13 | 2.1e-05 | 8.9e-16 |
| 10 | 30 | 5.7e-12 | 5.6e-05 | 6.4e-16 |
| 20 | 30 | 2.0e-11 | 1.0e-04 | 8.9e-16 |

## Ray-chart branch and bound: boxes to silver and gold (random rank r, d x d)

| d | r | U | L at stop | Gap at stop | Boxes to silver | to gold | to gap 0.01 | to gap 0.001 | Seconds to gold | Seconds |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 0.7134 | 0.7130 | 0.0004 | 254 | 1022 | 3070 | 7166 | 0.0 | 0 |
| 4 | 2 | 1.1203 | 1.1199 | 0.0004 | 254 | 1022 | 3070 | 6142 | 0.1 | 0 |
| 5 | 2 | 1.5486 | 1.5479 | 0.0006 | 254 | 1022 | 3070 | 5118 | 0.1 | 0 |
| 6 | 2 | 1.7223 | 1.7217 | 0.0006 | 254 | 1022 | 3070 | 7166 | 0.1 | 0 |
| 3 | 3 | 0.6120 | 0.6111 | 0.0009 | 14845 | 42493 | 100861 | 245245 | 3.2 | 16 |
| 4 | 3 | 1.0601 | 1.0592 | 0.0009 | 15869 | 45565 | 90621 | 173565 | 1.8 | 8 |
| 5 | 3 | 1.3858 | 1.3849 | 0.0009 | 13821 | 37373 | 78333 | 160253 | 2.3 | 12 |
| 6 | 3 | 1.7455 | 1.7445 | 0.0009 | 17917 | 63997 | 151037 | 319997 | 14.6 | 67 |
| 3 | 4 | 0.4841 | 0.3583 | 0.1258 | 598012 | not reached | not reached | not reached | – | 300 |
| 4 | 4 | 0.9275 | 0.6175 | 0.3100 | not reached | not reached | not reached | not reached | – | 300 |
| 5 | 4 | 1.3231 | 0.8784 | 0.4447 | not reached | not reached | not reached | not reached | – | 300 |
| 3 | 5 | 0.2696 | -2.5118 | 2.7815 | not reached | not reached | not reached | not reached | – | 301 |
| 4 | 5 | 0.8552 | -1.6989 | 2.5541 | not reached | not reached | not reached | not reached | – | 301 |

## Long ray-chart runs on suite instances (final code)

| Instance | Rank | L | U | Gap | Grade | Boxes processed | Seconds |
|---|---:|---:|---:|---:|:-:|---:|---:|
| random-d3-r4 | 4 | 0.5090 | 0.5185 | 0.0094 | gold | 2711548 | 1200 |

## Polynomial floor (al-lower Statement 16) across the suite

Per instance with numerical rank <= 32: every degree tried (highest first, stop at gold), its loss at the atoms (a floor on its gap), the lifted side, the proved L.

| Instance | Rank | Degree | Loss at atoms | Side | L | U | Gap | Grade | Seconds |
|---|---:|---:|---:|---:|---:|---:|---:|:-:|---:|
| iso_rot-d3-t0.1 | 9 | 4 | 0.0188 | 495 | 0.0000 | 0.0486 | 0.0486 | gold | 10.0 |
| iso_rot-d3-t0.5 | 9 | 4 | 0.0612 | 495 | 0.0000 | 0.6144 | 0.6144 | – | 9.6 |
| iso_rot-d3-t0.5 | 9 | 2 | 0.2858 | – | 0.0000 | 0.6144 | 0.6144 | screened out | 0.1 |
| iso_rot-d3-t0.9 | 9 | 4 | 0.0357 | 1287 | 0.8001 | 1.3850 | 0.5848 | – | 9.8 |
| iso_rot-d3-t0.9 | 9 | 2 | 0.1787 | 1287 | 0.3652 | 1.3850 | 1.0197 | – | 8.0 |
| werner_rot-d3-f-0.2 | 9 | 4 | 0.0217 | 495 | 0.0000 | 0.0815 | 0.0815 | silver | 9.8 |
| werner_rot-d3-f-0.2 | 9 | 2 | 0.0526 | 45 | 0.0000 | 0.0815 | 0.0815 | silver | 8.0 |
| werner_rot-d3-f-0.6 | 9 | 4 | 0.0261 | 1287 | 0.1678 | 0.4690 | 0.3011 | – | 5.1 |
| werner_rot-d3-f-0.6 | 9 | 2 | 0.1837 | 1287 | 0.0774 | 0.4690 | 0.3915 | – | 4.5 |
| werner_rot-d3-f-1.0 | 3 | 8 | 0.0000 | 45 | 0.9999 | 1.0001 | 0.0000 | gold | 0.2 |
| iso_pert-d3-e0.001 | 9 | 4 | 0.0613 | 495 | 0.0000 | 0.6121 | 0.6121 | – | 5.8 |
| iso_pert-d3-e0.001 | 9 | 2 | 0.2852 | – | 0.0000 | 0.6121 | 0.6121 | screened out | 0.0 |
| werner_pert-d3-e0.001 | 9 | 4 | 0.0265 | 1287 | 0.1665 | 0.4672 | 0.3006 | – | 6.6 |
| werner_pert-d3-e0.001 | 9 | 2 | 0.1835 | 1287 | 0.0756 | 0.4672 | 0.3914 | – | 8.7 |
| iso_pert-d3-e0.01 | 9 | 4 | 0.0626 | 495 | 0.0000 | 0.5919 | 0.5919 | – | 13.0 |
| iso_pert-d3-e0.01 | 9 | 2 | 0.2803 | – | 0.0000 | 0.5919 | 0.5919 | screened out | 0.1 |
| werner_pert-d3-e0.01 | 9 | 4 | 0.0277 | 1287 | 0.1473 | 0.4485 | 0.3011 | – | 13.2 |
| werner_pert-d3-e0.01 | 9 | 2 | 0.1819 | 1287 | 0.0578 | 0.4485 | 0.3906 | – | 8.7 |
| iso_pert-d3-e0.1 | 9 | 4 | 0.0651 | 495 | 0.0000 | 0.3994 | 0.3993 | – | 9.5 |
| iso_pert-d3-e0.1 | 9 | 2 | 0.2155 | – | 0.0000 | 0.3994 | 0.3993 | screened out | 0.0 |
| werner_pert-d3-e0.1 | 9 | 4 | 0.0355 | 1287 | 0.0008 | 0.3025 | 0.3016 | – | 6.1 |
| werner_pert-d3-e0.1 | 9 | 2 | 0.1461 | 45 | 0.0000 | 0.3025 | 0.3025 | – | 5.5 |
| random-d3-r2 | 2 | 8 | 0.0080 | 17 | 0.8248 | 0.8405 | 0.0157 | gold | 0.5 |
| random-d3-r4 | 4 | 8 | 0.0069 | 969 | 0.4873 | 0.5185 | 0.0311 | gold | 3.9 |
| random-d3-r8 | 8 | 6 | 0.0168 | 1716 | 0.0000 | 0.1373 | 0.1373 | silver | 112.8 |
| random-d3-r8 | 8 | 4 | 0.0361 | 330 | 0.0000 | 0.1373 | 0.1373 | silver | 24.0 |
| random-d3-r8 | 8 | 2 | 0.0858 | 36 | 0.0000 | 0.1373 | 0.1373 | silver | 22.3 |
| random-d3-r9 | 9 | 4 | 0.0154 | 495 | 0.0000 | 0.0477 | 0.0477 | gold | 5.9 |
| blocks-d3-a | 5 | 8 | 0.0000 | 1820 | 0.1098 | 0.2345 | 0.1246 | silver | 23.0 |
| blocks-d3-a | 5 | 6 | 0.0011 | 1820 | 0.1043 | 0.2345 | 0.1302 | silver | 26.5 |
| blocks-d3-a | 5 | 4 | 0.0186 | 1820 | 0.0856 | 0.2345 | 0.1488 | silver | 26.1 |
| blocks-d3-a | 5 | 2 | 0.0988 | 15 | 0.0000 | 0.2345 | 0.2345 | – | 23.8 |
| filtered-d3-s0.3 | 9 | 4 | 0.0693 | 495 | 0.0000 | 0.5448 | 0.5447 | – | 6.9 |
| filtered-d3-s0.3 | 9 | 2 | 0.2649 | – | 0.0000 | 0.5448 | 0.5447 | screened out | 0.0 |
| filtered-d3-s1.0 | 9 | 4 | 0.0451 | 495 | 0.0000 | 0.1578 | 0.1577 | silver | 7.4 |
| filtered-d3-s1.0 | 9 | 2 | 0.1001 | 45 | 0.0000 | 0.1578 | 0.1577 | silver | 4.9 |
| ppt-d3 | 4 | 8 | 0.0025 | 165 | 0.0000 | 0.2138 | 0.2137 | – | 3.5 |
| ppt-d3 | 4 | 6 | 0.0044 | 969 | 0.2068 | 0.2138 | 0.0068 | gold | 3.5 |
| noise-d3-p0.2 | 9 | 4 | 0.0000 | 495 | 0.0000 | 0.0001 | 0.0000 | gold | 12.0 |
| noise-d3-p0.5 | 9 | 4 | 0.0265 | 495 | 0.0000 | 0.2070 | 0.2070 | – | 12.1 |
| noise-d3-p0.5 | 9 | 2 | 0.1063 | 45 | 0.0000 | 0.2070 | 0.2070 | – | 8.7 |
| noise-d3-p0.9 | 9 | 4 | 0.0507 | 1287 | 0.3598 | 0.7515 | 0.3916 | – | 5.0 |
| noise-d3-p0.9 | 9 | 2 | 0.2125 | – | 0.0000 | 0.7515 | 0.7514 | screened out | 0.0 |
| thermal-d3-b0.5 | 9 | 4 | 0.0027 | 495 | 0.0000 | 0.0062 | 0.0061 | gold | 8.0 |
| thermal-d3-b2.0 | 9 | 4 | 0.0349 | 495 | 0.0000 | 0.2613 | 0.2613 | – | 7.3 |
| thermal-d3-b2.0 | 9 | 2 | 0.1372 | 45 | 0.0000 | 0.2613 | 0.2613 | – | 4.4 |
| thermal-d3-b8.0 | 5 | 8 | 1.2494 | – | 0.0000 | 0.9582 | 0.9582 | screened out | 0.5 |
| thermal-d3-b8.0 | 5 | 6 | 3.0366 | – | 0.0000 | 0.9582 | 0.9582 | screened out | 0.3 |
| thermal-d3-b8.0 | 5 | 4 | 0.0790 | 70 | 0.0000 | 0.9582 | 0.9582 | – | 16.2 |
| thermal-d3-b8.0 | 5 | 2 | 0.2592 | – | 0.0000 | 0.9582 | 0.9582 | screened out | 0.1 |
| iso_rot-d5-t0.1 | 25 | 2 | 0.0651 | 325 | 0.0000 | 0.0904 | 0.0903 | silver | 0.5 |
| iso_rot-d5-t0.5 | 25 | 2 | 0.4732 | – | 0.0000 | 0.9895 | 0.9895 | screened out | 0.1 |
| iso_rot-d5-t0.9 | 25 | 2 | 0.3190 | – | 0.0000 | 2.0553 | 2.0553 | screened out | 0.1 |
| werner_rot-d5-f-0.2 | 25 | 2 | 0.0526 | 325 | 0.0000 | 0.0815 | 0.0815 | silver | 0.5 |
| werner_rot-d5-f-0.6 | 25 | 2 | 0.1837 | 325 | 0.0000 | 0.4690 | 0.4690 | – | 0.5 |
| werner_rot-d5-f-1.0 | 10 | 4 | 0.0000 | 715 | 0.0000 | 1.0001 | 1.0000 | – | 5.0 |
| werner_rot-d5-f-1.0 | 10 | 2 | 0.0001 | 55 | 0.9999 | 1.0001 | 0.0001 | gold | 1.5 |
| iso_pert-d5-e0.001 | 25 | 2 | 0.4725 | – | 0.0000 | 0.9867 | 0.9867 | screened out | 0.1 |
| werner_pert-d5-e0.001 | 25 | 2 | 0.1835 | 325 | 0.0000 | 0.4672 | 0.4672 | – | 0.4 |
| iso_pert-d5-e0.01 | 25 | 2 | 0.4663 | – | 0.0000 | 0.9620 | 0.9620 | screened out | 0.1 |
| werner_pert-d5-e0.01 | 25 | 2 | 0.1823 | 325 | 0.0000 | 0.4525 | 0.4525 | – | 0.5 |
| iso_pert-d5-e0.1 | 25 | 2 | 0.3918 | – | 0.0000 | 0.7337 | 0.7337 | screened out | 0.1 |
| werner_pert-d5-e0.1 | 25 | 2 | 0.1484 | 325 | 0.0000 | 0.3088 | 0.3087 | – | 0.5 |
| random-d5-r2 | 2 | 8 | 0.0109 | 17 | 1.4314 | 1.4438 | 0.0123 | gold | 1.6 |
| random-d5-r4 | 4 | 8 | 0.0148 | 969 | 1.3344 | 1.3595 | 0.0250 | gold | 7.8 |
| random-d5-r8 | 8 | 6 | 0.0395 | 1716 | 0.8348 | 0.9626 | 0.1277 | silver | 67.3 |
| random-d5-r8 | 8 | 4 | 0.0739 | 1716 | 0.8003 | 0.9626 | 0.1622 | silver | 16.7 |
| random-d5-r8 | 8 | 2 | 0.2776 | – | 0.0000 | 0.9626 | 0.9626 | screened out | 0.1 |
| random-d5-r16 | 16 | 2 | 0.2294 | – | 0.0000 | 0.4804 | 0.4803 | screened out | 0.1 |
| random-d5-r25 | 25 | 2 | 0.0828 | 325 | 0.0000 | 0.1273 | 0.1273 | silver | 0.5 |
| blocks-d5-a | 13 | 4 | 0.0246 | 1820 | 0.1234 | 0.5955 | 0.4720 | – | 41.1 |
| blocks-d5-a | 13 | 2 | 0.1824 | 1820 | 0.1529 | 0.5955 | 0.4425 | – | 23.4 |
| blocks-d5-b | 9 | 4 | 0.0151 | 1287 | 0.2351 | 0.5327 | 0.2974 | – | 12.3 |
| blocks-d5-b | 9 | 2 | 0.1360 | 1287 | 0.1299 | 0.5327 | 0.4026 | – | 9.0 |
| filtered-d5-s0.3 | 25 | 2 | 0.4332 | – | 0.0000 | 0.8833 | 0.8833 | screened out | 0.2 |
| filtered-d5-s1.0 | 25 | 2 | 0.2630 | – | 0.0000 | 0.4826 | 0.4825 | screened out | 0.2 |
| ppt-d5 | 4 | 8 | 0.0027 | 969 | 0.2085 | 0.2138 | 0.0052 | gold | 5.9 |
| noise-d5-p0.2 | 25 | 2 | 0.0408 | 325 | 0.0000 | 0.0663 | 0.0663 | silver | 0.6 |
| noise-d5-p0.5 | 25 | 2 | 0.2695 | – | 0.0000 | 0.5859 | 0.5858 | screened out | 0.1 |
| noise-d5-p0.9 | 25 | 2 | 0.3155 | – | 0.0000 | 1.3978 | 1.3978 | screened out | 0.1 |
| thermal-d5-b0.5 | 25 | 2 | 0.0154 | 325 | 0.0000 | 0.0236 | 0.0235 | gold | 0.6 |
| thermal-d5-b2.0 | 25 | 2 | 0.2342 | – | 0.0000 | 0.5109 | 0.5109 | screened out | 0.1 |
| thermal-d5-b8.0 | 17 | 2 | 0.3124 | – | 0.0000 | 0.7188 | 0.7187 | screened out | 0.1 |
| random-d10-r2 | 2 | 8 | 0.0116 | 17 | 2.4780 | 2.4927 | 0.0146 | gold | 1.3 |
| random-d10-r4 | 4 | 8 | 0.0169 | 969 | 2.3736 | 2.4019 | 0.0282 | gold | 3.7 |
| random-d10-r8 | 8 | 6 | 0.0381 | 1716 | 2.1524 | 2.2853 | 0.1328 | silver | 87.3 |
| random-d10-r8 | 8 | 4 | 0.0894 | 1716 | 2.1221 | 2.2853 | 0.1631 | silver | 13.0 |
| random-d10-r8 | 8 | 2 | 0.3127 | – | 0.0000 | 2.2853 | 2.2852 | screened out | 0.1 |
| random-d10-r16 | 16 | 2 | 0.3885 | – | 0.0000 | 2.0078 | 2.0077 | screened out | 0.1 |
| random-d10-r32 | 32 | 2 | 0.4807 | – | 0.0000 | 1.5668 | 1.5668 | screened out | 0.1 |
| ppt-d10 | 12 | 4 | 0.0175 | 1365 | 0.0000 | 0.2138 | 0.2137 | – | 12.6 |
| ppt-d10 | 12 | 2 | 0.1172 | 1365 | 0.0350 | 0.2138 | 0.1786 | silver | 6.0 |
| random-d20-r2 | 2 | 8 | 0.0133 | 17 | 3.5906 | 3.6051 | 0.0144 | gold | 1.0 |
| random-d20-r4 | 4 | 8 | 0.0163 | 969 | 3.4807 | 3.5029 | 0.0220 | gold | 5.4 |
| random-d20-r8 | 8 | 6 | 0.0364 | 1716 | 3.3291 | 3.4316 | 0.1024 | silver | 111.8 |
| random-d20-r8 | 8 | 4 | 0.0926 | 1716 | 3.2937 | 3.4316 | 0.1378 | silver | 21.0 |
| random-d20-r8 | 8 | 2 | 0.3172 | 1716 | 3.0197 | 3.4316 | 0.4118 | – | 20.1 |
| random-d20-r16 | 16 | 2 | 0.3381 | – | 0.0000 | 3.3211 | 3.3210 | screened out | 0.2 |
| random-d20-r32 | 32 | 2 | 0.3994 | – | 0.0000 | 3.1341 | 3.1341 | screened out | 0.5 |
| ppt-d20 | 24 | 2 | 0.1172 | 300 | 0.0000 | 0.2138 | 0.2137 | – | 0.4 |
| random-d5-r16 | 16 | 4 | 0.0777 | 3876 | 0.0000 | 0.4804 | 0.4803 | – | 275.9 |
| blocks-d5-b | 9 | 6 | 0.0019 | 6435 | 0.3202 | 0.5327 | 0.2123 | – | 948.5 |
| random-d10-r16 | 16 | 4 | 0.1024 | 3876 | 1.5522 | 2.0078 | 0.4554 | – | 160.1 |
| random-d20-r16 | 16 | 4 | 0.1081 | 3876 | 2.9657 | 3.3211 | 0.3553 | – | 208.6 |

## Tree on reduced matrices (Statement 11 of al-lower): leaves to silver and gold

| d | r | U | L at stop | Gap at stop | Leaves to silver | to gold | to gap 0.01 | Leaves processed | Seconds |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 0.0652 | 0.0644 | 0.0008 | 2543 | 6127 | 9711 | 14319 | 1 |
| 2 | 3 | 0.0012 | -0.0031 | 0.0043 | 2543 | 18927 | 217071 | 911855 | 120 |
| 2 | 4 | 0.0738 | 0.0504 | 0.0234 | 4079 | 150511 | not reached | 637423 | 120 |
| 3 | 2 | 0.7134 | 0.6617 | 0.0518 | 85503 | not reached | not reached | 675839 | 120 |
| 3 | 3 | 0.6120 | 0.3015 | 0.3105 | not reached | not reached | not reached | 712191 | 120 |
| 3 | 4 | 0.4841 | 0.0435 | 0.4406 | not reached | not reached | not reached | 559103 | 120 |
| 3 | 9 | 0.1374 | -0.7066 | 0.8439 | not reached | not reached | not reached | 207871 | 120 |
| 4 | 2 | 1.1203 | -0.6203 | 1.7406 | not reached | not reached | not reached | 726015 | 120 |
| 4 | 4 | 0.9275 | -1.1100 | 2.0376 | not reached | not reached | not reached | 557055 | 120 |
| 4 | 16 | 0.0855 | -2.0115 | 2.0969 | not reached | not reached | not reached | 81919 | 120 |

## Upper endpoint against the initial number of atoms (al-fast --m, 500 iterations)

| Instance | U at default (suite run) | U by initial atoms m (atoms returned) |
|---|---:|---|
| random-d5-r8 | 0.9626 | m=16: 0.9626 (19, 0 s); m=32: 0.9626 (32, 0 s); m=64: 0.9626 (64, 0 s); m=128: 0.9626 (128, 0 s) |
| random-d5-r16 | 0.4803 | m=32: 0.4803 (36, 1 s); m=64: 0.4793 (64, 1 s); m=128: 0.4792 (128, 1 s); m=256: 0.4792 (256, 2 s) |
| random-d5-r25 | 0.1273 | m=50: 0.1271 (54, 2 s); m=100: 0.1257 (100, 1 s); m=200: 0.1256 (200, 1 s); m=400: 0.1256 (400, 2 s) |
| random-d10-r16 | 2.0077 | m=32: 2.0077 (36, 1 s); m=64: 2.0022 (68, 1 s); m=128: 2.0020 (127, 1 s); m=256: 2.0019 (254, 1 s) |
| random-d10-r32 | 1.5668 | m=64: 1.5668 (68, 1 s); m=128: 1.5500 (132, 2 s); m=256: 1.5482 (252, 2 s); m=512: 1.5477 (493, 4 s) |
| random-d10-r64 | 0.8728 | m=128: 0.8728 (132, 3 s); m=256: 0.8360 (260, 6 s); m=512: 0.8307 (512, 6 s); m=1024: 0.8298 (1024, 16 s) |
| random-d10-r100 | 0.3419 | m=200: 0.3408 (204, 18 s); m=400: 0.2986 (404, 36 s); m=800: 0.2921 (800, 41 s); m=1600: 0.2906 (1600, 45 s) |
| random-d20-r400 | 0.7272 | m=800: 0.5617 (6278, 1097 s); m=1600: 0.5616 (6189, 2489 s) |

## Near-symmetric states at d = 20: interval against the distance eps

| Class | eps | L | U (transported, Statement 13) | U (al-fast) | Gap | Grade | L from |
|---|---:|---:|---:|---:|---:|:-:|---|
| iso_pert | 0.001 | 2.0762 | 2.0763 | 2.0889 | 0.0000 | gold | caf |
| iso_pert | 0.003 | 2.0687 | 2.0689 | – | 0.0001 | gold | caf |
| iso_pert | 0.01 | 2.0425 | 2.0434 | 2.0562 | 0.0008 | gold | caf |
| iso_pert | 0.03 | 1.9679 | 1.9747 | – | 0.0067 | gold | caf |
| iso_pert | 0.05 | 1.8931 | 1.9109 | – | 0.0177 | gold | caf |
| iso_pert | 0.1 | 1.7062 | 1.7698 | 1.7608 | 0.0545 | silver | caf |
| iso_pert | 0.2 | 1.3332 | 1.5440 | – | 0.2107 | – | caf |
| werner_pert | 0.001 | 0.4674 | 0.4675 | 0.4689 | 0.0000 | gold | frame_werner |
| werner_pert | 0.003 | 0.4643 | 0.4646 | – | 0.0002 | gold | frame_werner |
| werner_pert | 0.01 | 0.4535 | 0.4557 | 0.4554 | 0.0018 | gold | frame_werner |
| werner_pert | 0.03 | 0.4230 | 0.4385 | – | 0.0154 | gold | frame_werner |
| werner_pert | 0.05 | 0.3930 | 0.4300 | – | 0.0370 | gold | frame_werner+ |
| werner_pert | 0.1 | 0.3215 | 0.4382 | 0.3772 | 0.0556 | silver | frame_werner |
| werner_pert | 0.2 | 0.1913 | 0.5417 | – | 0.3503 | – | frame_werner |
