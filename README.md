# Homebrew tap for FastPad

Install [FastPad](https://iposho.github.io/fastpad/en/) on macOS 13 or later.

```sh
brew install --cask iposho/tap/fastpad
```

If Homebrew asks for confirmation, review the [cask](Casks/fastpad.rb) before trusting it.
If you installed FastPad manually, quit it and move the existing app out of Applications before installing the cask. Leave the session folder in place.

```sh
brew update
brew upgrade --cask iposho/tap/fastpad
```

To remove the app, run `brew uninstall --cask iposho/tap/fastpad`. This leaves your drafts in Application Support.

The cask uses the universal DMG from [FastPad releases](https://github.com/iposho/fastpad/releases). A scheduled job checks hourly for stable releases. It can also be triggered manually. Each update verifies the DMG against the GitHub asset digest and published checksums.
