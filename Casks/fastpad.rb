cask "fastpad" do
  version "0.2.2"
  sha256 "70e5b111e74da54d408e63a247b6834bd55f4b700f4a2f1429cc6b1d59182187"

  url "https://github.com/iposho/fastpad/releases/download/v#{version}/FastPad-#{version}.dmg"
  name "FastPad"
  desc "Text editor that restores tabs, drafts and unsaved edits"
  homepage "https://iposho.github.io/fastpad/"

  depends_on macos: ">= :ventura"

  app "FastPad.app"
end
