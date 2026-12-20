# Darkline

[![Powered By: COPR](https://img.shields.io/badge/Powered_by-COPR-blue?style=flat-square)](https://copr.fedorainfracloud.org/)
![Architecture: x86_64](https://img.shields.io/badge/Architecture-x86__64-blue?style=flat-square)
![Architecture: aarch64](https://img.shields.io/badge/Architecture-aarch64-blue?style=flat-square)
[![Latest Version](https://img.shields.io/badge/dynamic/json?color=blue&label=Version&query=builds.latest.source_package.version&url=https%3A%2F%2Fcopr.fedorainfracloud.org%2Fapi_3%2Fpackage%3Fownername%3Dscottames%26projectname%3Danomalyco%26packagename%3Ddarkline%26with_latest_build%3DTrue&style=flat-square&logoColor=blue)](https://copr.fedorainfracloud.org/coprs/scottames/anomalyco/package/darkline/)
[![COPR build status](https://copr.fedorainfracloud.org/coprs/scottames/anomalyco/package/darkline/status_image/last_build.png)](https://copr.fedorainfracloud.org/coprs/scottames/anomalyco/package/darkline/)

## About

[Darkline](https://anoma.ly/darkline) is a native PDF reader and editor from
[Anomaly](https://github.com/anomalyco). The package includes the desktop app
and [CLI with MCP support](https://anoma.ly/darkline/cli-mcp/).

This package republishes the official stable upstream RPM with pinned SHA-256
checksums. It does not rebuild Darkline from source.

### Bugs

- **Application bugs**
  - Report to the [Darkline repository](https://github.com/anomalyco/darkline/issues).
- **Packaging bugs**
  - Report to [this GitHub project](https://github.com/scottames/copr/issues).

## Installation

```bash
sudo dnf copr enable scottames/anomalyco
sudo dnf install darkline
```

Launch Darkline from the application menu, or run `darkline --help` for CLI
commands.

## Updating

```bash
sudo dnf upgrade darkline
```
