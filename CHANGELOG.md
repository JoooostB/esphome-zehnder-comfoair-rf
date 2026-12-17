# Changelog

## Unreleased

- Add a `model:` option (`comfoair` default, `comfofan_s`). A ComfoFan S now sets speed by
  voltage (0x01) instead of a preset (0x02), fixing the speed reverting shortly after being set,
  and skips the ComfoAir-only acknowledgement frame.

## v1.0.0 (unreleased)

- First plug-and-play release: Improv (BLE + serial), captive portal, provisioning window,
  dashboard adoption, factory reset, browser flashing.
- Fan/timer logic unchanged from the previously shipped configuration.
