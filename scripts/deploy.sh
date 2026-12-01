#!/usr/bin/env bash
# Publish the site to Cloudflare Pages (project rtr-home -> https://rtr-home.pages.dev).
# Only the site files are uploaded: not the README, scripts or captures.
# Needs wrangler, signed in with `wrangler login`.
set -euo pipefail
cd "$(dirname "$0")/.."
out="$(mktemp -d)"
trap 'rm -rf "$out"' EXIT
cp -R index.html _headers assets "$out"/
wrangler pages deploy "$out" --project-name=rtr-home --branch=main --commit-hash="$(git rev-parse HEAD)" --commit-message="$(git log -1 --format=%s)" --commit-dirty=true
