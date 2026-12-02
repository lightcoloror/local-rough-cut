# Synthetic review walkthrough provenance

This candidate builds on the public `lightcoloror/local-rough-cut` P1 branch at commit `fd91474e3e5368fd71aaf2bbba80785efc425adc`. The new `demo-review` command orchestrates the existing `demo`, `review` and `retime-srt` functions with the already included project-written synthetic SRT. It does not introduce another renderer or copy third-party source or media.

The additions are project-authored and offered under the existing Apache-2.0 license. This source tree uses Python/psutil and external FFmpeg/ffprobe under the existing notices. The walkthrough generates video and runtime receipts locally.
