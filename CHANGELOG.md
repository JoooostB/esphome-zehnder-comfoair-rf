# Changelog

## Unreleased

- Add a `model:` option (`comfoair` default, `comfofan_s`). A ComfoFan S is a timed-boost device,
  so it is driven exactly the way its own timer remote broadcasts: a timer frame (0x03)
  identifying as a timer remote (tx_type 0x16), sent broadcast (rx_id 0x00), with the speed byte
  and a duration in minutes. The unit counts the timer down itself, so the setting holds with no
  keep-alive and no stutter, and the ComfoAir-only acknowledgement frame (0x05), which made a
  ComfoFan S revert, is skipped. Confirmed against captured working frames.
- Stop the periodic status query on a ComfoFan S: its query (0x10, "query with repeat") made the
  unit retransmit and briefly interrupted the fan every `update_interval`. The ComfoFan S now
  tracks the commanded state locally instead of polling, so the host config's reconciliation loop
  no longer re-broadcasts the speed every few seconds (which stuttered the fan).
- Add a `zehnder-comfofan-s.yaml` config for ComfoFan S units, separate from the ComfoAir release
  template (which is unchanged). Its "Fan speed" select is `Normal` and `Boost 10 / 30 / 60 min`
  (boosts run the unit at maximum, `Normal` holds it at low) instead of the ComfoAir `Speed 1/2/3`
  presets, which the hardware does not support; the fan entity (no usable speed slider on this
  model) is hidden, leaving the select and the "Timer" sensor as the controls. It builds from the
  local components in the checkout.
- CI publishes an app-only image (`.app.bin`, flash at 0x10000) when the build emits one, so an
  update can keep Wi-Fi and the pairing instead of re-pairing; the full `.factory.bin` stays too.

## v1.0.0 (unreleased)

- First plug-and-play release: Improv (BLE + serial), captive portal, provisioning window,
  dashboard adoption, factory reset, browser flashing.
- Fan/timer logic unchanged from the previously shipped configuration.
