# Release Notes

## v6.1.1

### Updated

- Built with the built-in Rust targets (`thumbv6m-none-eabi`, `thumbv8m.main-none-eabi`) instead of the custom target specs, and `ledger_device_sdk` 1.47.1.

## v6.1.0

### Added

- Support for Protocol 27 (CAP-71): transactions carrying the new `SOROBAN_CREDENTIALS_ADDRESS_V2` and `SOROBAN_CREDENTIALS_ADDRESS_WITH_DELEGATES` credential types are now parsed, and Soroban authorization payloads using `ENVELOPE_TYPE_SOROBAN_AUTHORIZATION_WITH_ADDRESS` can be signed, with the address the signature is bound to shown during review.

### Updated

- Authorization entries with `Address`, `Address V2` or `Address with Delegates` credentials are now shown during review, including the authorizing address, its nonce, signature expiration, and any delegated signers. Previously only source-account entries were displayed and the others were silently skipped.
- Each Soroban authorization entry with source-account credentials is now displayed in full from its root invocation; previously the root was assumed to match the invoked host function and was never shown, hiding the actual authorized call when they differ.
- A source-account authorization entry whose root invocation is exactly the invoked contract call and that has no sub-invocations is no longer displayed, since it authorizes nothing beyond the call already shown. This removes a verbatim repeat from roughly two thirds of Soroban transactions.
- Authorization entries are now labeled `Authorization` with a hierarchical index (e.g. `1`, `1-1`, `1-2-1`), replacing the `Nested Authorization` label.
- The `Nested Authorization` setting has been renamed to `Authorization Details`; when disabled, authorization trees in transactions are not displayed at all.
- Add support for the USDT0 token.

## v6.0.2

### Updated

- Add support for SolvBTC and xSolvBTC tokens.

## v6.0.0

### Updated

- Display request intent on the first page (e.g., `Sign transaction to send USDC`).
- Add support for all SCVal types.
- Improved display for Path Payment operations when used for swaps, now clearly indicating swap operations rather than account-to-account transfers.
- Add support for `STRKEY_LIQUIDITY_POOL` and `STRKEY_CLAIMABLE_BALANCE` address types introduced in SEP-0023 v1.3.0.
- Add support for sign message requests as defined in SEP-0053.
- Display complete Claimant information for `CreateClaimableBalanceOperation`.
- Precondition information (TimeBounds, LedgerBounds, etc.) is now hidden by default and can be enabled in settings.
- Sequence Number and Nonce are now hidden by default and can be enabled in settings.
- Transaction account is now hidden by default when it matches the signing account and can be enabled in settings.
- Add setting to disable Nested Authorization display to reduce confirmation steps (enabled by default).
- Add full support for Stellar Asset Token interface with significantly expanded token coverage, including most commonly used tokens in the ecosystem.
- Blind signing option has been re-added to settings and is disabled by default. If you need to use blind signing, please enable this option in settings. Warning messages for blind signing have also been improved.
- Removed plugin system due to low usage rates.
- Other UX improvements and bug fixes.

## v5.6.0

### Added

- Apex p support.

### Removed

- NanoS support

## v5.5.0

### Updated

- Optimize the signing process and add necessary alerts.
- Add support for more Soroban tokens.
- Bug fixes.

## v5.4.1

### Updated

- Optimize interactive prompt messages.
- Optimize the flow for confirming addresses on Stax.

## v5.4.0

### Updated

- `GET_APP_CONFIGURATION` will return the maximum size of the transaction's signature base that the device can process.
- The maximum transaction size limit has been increased to 1,536 bytes. (Ledger Nano S)
- The maximum transaction size limit has been increased to 10,240 bytes. (Ledger Nano S Plus, Ledger Nano X and Ledger Stax)

## v5.3.4

### Updated

- Optimize information display.

## v5.3.3

### Updated

- Fix bugs.

## v5.3.2

### Updated

- Optimize information display.

## v5.3.1

### Updated

- Check the validity of the transaction before starting the review.

## v5.3.0

### Updated

- Support displaying nested authorization.
- Add built-in XLM and USDC Soroban Token plugin.

## v5.2.0

### Updated

- Add support for Stellar Soroban.
- Add support for plugins.
- Fix bugs.

## v4.0.0

### Updated

- Added a `Sequence Number` setting: `Displayed` or `NOT Displayed`, default to `NOT Displayed`.
- Optimized the display of amount. (ex. `10000000 XLM` -> `10,000,000 XLM`)
- Optimized the display of offer price.
- Optimize the display of `Memo Text` and `Manage Data Value`, if they are printable ASCII characters, they will be printed directly, otherwise display the base64 encoded summary.
- In some common operations, the prompt for the operation type was removed.
- Other UX improvements.
- Other bugfixes.
- Refactored this app based on [app-boilerplate](https://github.com/ledgerhq/app-boilerplate).
- Refactored unit tests and added full e2e tests.
- Added APDU documentation.

### Breaking Changes

- Removed keypair validation in `GET_PUBLIC_KEY` command. If necessary, we recommend that you ask the user to confirm the address on the device.
- Removed support for the `KEEP_ALIVE` command at the app layer.

## v3.0 Multi-operation details support and U2F connection keep-alive

Support for showing details of multi-operation transactions has been added. Previously, multi-operation transactions could only be signed using the hash-signing method. Transaction envelopes of up to 1.5kb in size are supported\*, covering most Stellar usage scenarios.

A U2F connection keep-alive has been implemented to prevent connections from timing out after 30 seconds when using Chrome.

Transaction details now include operation source (if specified), transaction source, transaction time bounds (if specified), sequence number, memo type, base64-encoded managed data values. Detail display for set options has been improved: flags are now in human readable format, thresholds and master weight are represented separately, and add and remove signer is more descriptive too with the pre-auth and hash(x) signer keys shown in their base32-encoded form.

Support for new Stellar operation 'Bump Sequence' was added.

The native asset is no longer assumed to be XLM when showing amounts. Instead, amounts in native assets are qualified as XLM only if the network id matches either Stellar public network or test network ids. Otherwise native amounts are qualified as 'native'.

This release also uses the new SDK built-in U2F support which means that the user no longer needs to set the browser mode when switching between host applications that use different transport protocols.

\*To give an idea: this allows for 25 XLM payment, 23 change trust operations, 17 manage offer operations where one of the assets is native, 15 set options operations where the master weight, a threshold and a signer are specified, 9 set options operations where all the options are specified, or 5 path payment operations where both send and receive assets are non-native and two hops are specified.

## v2.1 Hash signing support

This release adds a mode to sign the hash of the transaction. Transaction details are not shown in this mode.

## v2.0 Ledger Blue support

This release features full support for displaying the details for all operations possible on the Stellar network and adds Ledger Blue support.
Operations added are: path payment, create passive offer, set options, allow/revoke trust, account merge, inflation, and manage data.

- Ledger Blue support
- Display details for all types of operations
- Display full memo and hash type memo as hash summary
- Fix 'Price is not correctly qualified for Offer operations'

## v1.1

Initial release
