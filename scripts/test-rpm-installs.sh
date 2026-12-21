#!/usr/bin/env bash
# Run as root inside a disposable native Fedora container. Examples:
#   bash scripts/test-rpm-installs.sh PROJECT RPM_DIRECTORY
#   bash scripts/test-rpm-installs.sh PROJECT --published PACKAGE...
set -euo pipefail
project=${1:?expected a project}
source=${2:?expected an RPM directory or --published}
shift 2
release=$(rpm -E '%fedora')
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
repo_args=()

# Optional project settings: runtime COPRs for a first build, extra packages
# to exercise on partial PRs, and assertions after each successful install.
runtime_coprs=()
also_install=()
check_installed() { :; } # arguments: install root, package name
if [[ -f "$project/scripts/install-checks.sh" ]]; then
  # shellcheck source=/dev/null
  source "$project/scripts/install-checks.sh"
fi

if [[ $source == --published ]]; then
  dnf -y copr enable "scottames/$project"
  packages=("${@:?expected published package names}")
else
  dir=$(realpath "$source")
  shopt -s nullglob
  packages=("$dir"/*.rpm)
  if ((${#packages[@]} == 0)); then echo "No RPMs in $dir" >&2; exit 1; fi
  dnf -y install createrepo_c
  createrepo_c "$dir"
  # Prefer PR siblings even if their NEVRA also exists in the published repo.
  repo_args=(--repofrompath="pr,file://$dir" --setopt=pr.priority=1 --setopt=pr.gpgcheck=0)
  if [[ ${USE_PROJECT_COPR:-false} == true ]]; then
    dnf -y copr enable "scottames/$project"
  else
    for copr in "${runtime_coprs[@]}"; do dnf -y copr enable "$copr"; done
  fi
fi

declare -A tested=()
for pkg in "${packages[@]}" "${also_install[@]}"; do
  name=$pkg
  if [[ $pkg == /*.rpm ]]; then
    name=$(rpm -qp --qf '%{NAME}' "$pkg")
  elif [[ -v tested[$name] ]]; then
    continue
  fi
  echo "Testing install of $pkg"
  root=$(mktemp -d "$scratch/root.XXXXXX")
  dnf -y --use-host-config --releasever="$release" --installroot="$root" \
    --setopt=install_weak_deps=False "${repo_args[@]}" install "$pkg"
  installed=$(rpm --root "$root" -q --qf '%{NEVRA}\n' "$name")
  if [[ $pkg == /*.rpm ]]; then
    grep -Fx -- "$(rpm -qp --qf '%{NEVRA}' "$pkg")" <<< "$installed"
  fi
  check_installed "$root" "$name"
  tested[$name]=1
  rm -rf "$root"
done
