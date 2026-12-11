# Darknyx preprint benchmark companion

The local and historical devnet records support the evaluation tables in the
preprint. Both local workloads and the historical devnet runs used synthetic orders.

- `local/` has the two serial nine-fill conditions, independently decoded
  ledger records, circuit artifact measurements, and signed transaction sizes.
  The production engine ran with Arkworks and Wasmer on two shards on a local
  Surfpool ledger with the dstack guest simulator. It submitted the next ask
  after the preceding fill confirmed.
  The local checkout was `98b78257b2386fda0eb1f63383fca554a1def7b6`,
  with a serial-workload addition to the load generator. The host was an Apple
  M3 with 16 GiB of memory, macOS arm64, and Rust 1.93.0. Surfpool reported
  version 1.7.0 and the guest simulator was dstack v0.5.9.
- `historical-devnet/` has four September 2026 CVM batch captures, one per
  submission strategy. They share a digest-pinned CPU-only TDX configuration.
  Each trace carries a hashed boot identifier. Image provenance, checksums,
  and verified aggregates appear in the manifest.

Run `python3 verify_results.py` from this directory to reproduce the two
comparison tables from the archived inputs. The script requires only Python's
standard library. Rerunning the workloads requires the protocol source,
compiled programs and circuit artifacts, and the corresponding local or cloud
fixture described in the manuscript.
