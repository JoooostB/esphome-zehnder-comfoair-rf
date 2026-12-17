# Changelog

## Unreleased

- Add a `model:` option (`comfoair` default, `comfofan_s`). A ComfoFan S now sets speed by
  voltage (0x01) instead of a preset (0x02), fixing the speed reverting shortly after being set,
  and skips the ComfoAir-only acknowledgement frame.
- Stop the periodic status query on a ComfoFan S: its query (0x10, "query with repeat") made the
  unit retransmit and briefly interrupted the fan every `update_interval`. The ComfoFan S now
  tracks state from its set-command acknowledgements instead of polling.
- Record the commanded speed on a ComfoFan S so the host config's reconciliation loop no longer
  re-broadcasts the speed every few seconds (which stuttered the fan), and always send a ComfoFan
  S speed as a single plain voltage hold rather than alternating voltage and timer frames.
- Drive a ComfoFan S the way its own remote does: a ComfoFan S is a timed-boost device, so send
  the speed as a timer frame (0x03) identifying as a timer remote (tx_type 0x16) and broadcast
  (rx_id 0x00). The unit counts the timer down itself, so the speed holds with no keep-alive and
  no stutter. Confirmed against a captured working frame.
- CI publishes an app-only image (`.app.bin`, flash at 0x10000) when the build emits one, so an
  update can keep Wi-Fi and the pairing instead of re-pairing; the full `.factory.bin` stays too.

## v1.0.0 (unreleased)

- First plug-and-play release: Improv (BLE + serial), captive portal, provisioning window,
  dashboard adoption, factory reset, browser flashing.
- Fan/timer logic unchanged from the previously shipped configuration.
