# Audio source integrity and reconstruction — method candidate

Status: CANDIDATE_REQUIRES_REVALIDATION. Scope: audio-dependent editing, selective preservation, restoration or original-source continuation. Not an executor, rights grant, recognition service or verified restoration claim. Whole-stream packet-copy remains an existing specialized route; do not force reconstruction into routine edits.

## Define the actual promise before editing

Distinguish whole-stream or retained-range encoded packet identity, decoded PCM identity, perceptual preservation, selective component retention/exclusion, and original-source reconstruction. Bind exact source version, channels, retained/excluded intervals, overlapping roles, permitted transformations and requested synchronization. The first three identity modes use the existing typed contract where applicable; role selection and reconstruction are separate professional obligations, not silently mapped to BITSTREAM_IDENTITY. Verify allowed operations and rights before acquiring or transferring external audio. Do not assume a mixed recording has separable stems.

For continuation, identify the recording/version, not merely song title; inspect authorized reference bytes, establish the source and target time mapping and prove the extension from that reference. Compare reuse of existing material, authorized original reference, controlled reconstruction and transparent partial result; looping or substituting a similar track is not exact original continuation. If tempo or pitch is fixed, retime only the authorized picture or choose a compatible cut. Unavailable reference or overlapping inseparable components leaves the relevant obligation OPEN, not success.

## Evidence-specific verification

- Packet identity: compare ordered encoded packet hashes for the exact retained range, with time-base/boundary evidence; whole-file hash is not equivalent. Preserve the existing source-bound verifier.
- PCM identity: compare decoded samples with exact channel layout, time alignment, sample rate and representation; distinguish alignment, codec delay and resampling from identity.
- Signal similarity: use aligned windows with adequate non-silent content. For diagnostic downmixed/resampled copies, report actual preprocessing, window positions, signed correlation, lag, omitted areas and tested channel scope. A near-one correlation can coexist with gain changes, a replaced tail, speech on another channel or untested intervals. No universal pass threshold or proof of subjective listening follows.
- Semantic scope: listen to or otherwise independently establish retained and excluded components, including seams and mixed roles. Low correlation with a removed interval is not proof that its content is absent elsewhere. Unknown remains unknown.
- Reconstruction: reference identity, consistent time mapping, overlap and extension matches, junction quality, source rights and audible pitch/tempo/sync are separate. Matching the overlap cannot certify a novel tail. Duration and full decode check transport only.

Inspect actual output and source versions; use appropriately independent evidence for each claimed result. For current FFmpeg behavior read primary docs: https://ffmpeg.org/ffmpeg-filters.html (atrim, asetpts, setpts, axcorrelate, acrossfade); atrim does not reset timestamps, so time maps need explicit treatment. Fingerprinting can be useful for candidate discovery, not automatically proof of short query identity or exact edit lineage; see https://github.com/acoustid/chromaprint. A reference-based local alignment may be cheaper and stronger than a remote recognizer when the reference is known.

## Regression and rollback

Test preserved full stream, eligible prefix, a re-encoded but similar section, a replaced suffix, gain/phase/lag change, silence, mixed speech/music and a changed source. Do not label diagnostic similarity as independent perceptual acceptance. On failed identity or missing external reference, return to last valid source and revise the actual method/contract; never silently downgrade a hard promise. External matching, semantic listening, and independent real-task validation remain conditional capabilities.