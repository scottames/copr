#!/usr/bin/env bash
# Resolve cachix once, then follow only immutable source references.
set -euo pipefail
spec=${1:-noctalia/umbriel.spec}
project=noctalia-dev/umbriel
commit_json=$(curl -fsSL --retry 3 "https://api.github.com/repos/$project/commits/cachix")
commit=$(jq -er '.sha | select(test("^[0-9a-f]{40}$"))' <<< "$commit_json")
stamp=$(jq -er '.commit.committer.date | fromdateiso8601 | strftime("%Y%m%d%H%M%S")' <<< "$commit_json")
portal=$(curl -fsSL --retry 3 "https://raw.githubusercontent.com/$project/$commit/flake.lock" |
  jq -er '.nodes[.nodes.root.inputs["xdg-desktop-portal-umbriel"]].locked |
    select(.type == "github" and .owner == "noctalia-dev" and .repo == "xdg-desktop-portal-umbriel") |
    .rev | select(test("^[0-9a-f]{40}$"))')
old=$(awk '$1 == "Version:" {print $2}' "$spec")
[[ $old =~ ^0~git[0-9]{14}$ ]]
if grep -Fxq "%global commit $commit" "$spec" && grep -Fxq "%global portal_commit $portal" "$spec"; then
  exit 0
fi
if [[ "0~git$stamp" < "$old" || "0~git$stamp" == "$old" ]]; then
  echo "Refusing a non-increasing Umbriel snapshot: $stamp ($commit)" >&2
  exit 1
fi
sed -i -E \
  -e "s/^%global commit [0-9a-f]{40}$/%global commit $commit/" \
  -e "s/^%global portal_commit [0-9a-f]{40}$/%global portal_commit $portal/" \
  -e "s/^Version:.*/Version:        0~git$stamp/" \
  -e 's/^Release:.*/Release:        %autorelease/' "$spec"
grep -Fxq "%global commit $commit" "$spec"
grep -Fxq "%global portal_commit $portal" "$spec"
