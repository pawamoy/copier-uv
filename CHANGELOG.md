# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](http://keepachangelog.com/en/1.0.0/)
and this project adheres to [Semantic Versioning](http://semver.org/spec/v2.0.0.html).

<!-- insertion marker -->
## [1.17.1](https://github.com/pawamoy/copier-uv/releases/tag/1.17.1) - 2026-12-20

<small>[Compare with 1.17.0](https://github.com/pawamoy/copier-uv/compare/1.17.0...1.17.1)</small>

### Bug Fixes

- Fix spacing in workflow file ([211cffc](https://github.com/pawamoy/copier-uv/commit/211cffc9ac29bf32589a24d44ad6e40e6b8b7d7e) by Timothée Mazzucotelli).

## [1.17.0](https://github.com/pawamoy/copier-uv/releases/tag/1.17.0) - 2026-12-20

<small>[Compare with 1.16.2](https://github.com/pawamoy/copier-uv/compare/1.16.2...1.17.0)</small>

### Features

- Choose whether macOS and Windows are tested in CI ([e8c43d2](https://github.com/pawamoy/copier-uv/commit/e8c43d25f6373f8c3c8b7ea48ce4d947ba5f4e60) by Timothée Mazzucotelli).

### Code Refactoring

- Rework how sponsors are computed ([3022d45](https://github.com/pawamoy/copier-uv/commit/3022d45e904523080720e5fe21719ca55a453826) by Timothée Mazzucotelli).

## [1.16.2](https://github.com/pawamoy/copier-uv/releases/tag/1.16.2) - 2026-12-16

<small>[Compare with 1.16.1](https://github.com/pawamoy/copier-uv/compare/1.16.1...1.16.2)</small>

### Bug Fixes

- Disable PNG optimization (to avoid having to install pngquant in CI) ([6b45023](https://github.com/pawamoy/copier-uv/commit/6b450232b747db81be0968db2eec9b887e4d6147) by Timothée Mazzucotelli).

## [1.16.1](https://github.com/pawamoy/copier-uv/releases/tag/1.16.1) - 2026-12-16

<small>[Compare with 1.16.0](https://github.com/pawamoy/copier-uv/compare/1.16.0...1.16.1)</small>

### Code Refactoring

- Don't continue on error in CI ([bc6da75](https://github.com/pawamoy/copier-uv/commit/bc6da75b3116d0dc61a09c192fa445abdc2f498b) by Timothée Mazzucotelli).
- Drop sponsors workflow, write contents directly in the template ([8ef1dad](https://github.com/pawamoy/copier-uv/commit/8ef1dad43b991a9abedf9bf55c8bfb0c6fce663f) by Timothée Mazzucotelli).

## [1.16.0](https://github.com/pawamoy/copier-uv/releases/tag/1.16.0) - 2026-11-27

<small>[Compare with 1.15.7](https://github.com/pawamoy/copier-uv/compare/1.15.7...1.16.0)</small>

### Features

- Enable llmstxt, minify, optimize and privacy plugins ([4124367](https://github.com/pawamoy/copier-uv/commit/4124367747683d41470f7cf9e34c27e2f09aaddf) by Timothée Mazzucotelli).
- Deploy docs with versioning ([8040fdb](https://github.com/pawamoy/copier-uv/commit/8040fdb1edf0cf3eb830f3ec928e810367f267cb) by Timothée Mazzucotelli). [Issue-34](https://github.com/pawamoy/copier-uv/issues/34)

### Bug Fixes

- Tell optimize plugin to ignore favicon.png ([3ac8df1](https://github.com/pawamoy/copier-uv/commit/3ac8df1da163a7f19975d0b52d962e500b795a2c) by Timothée Mazzucotelli).

### Code Refactoring

- Resolve type-ignore comments ([9a48efd](https://github.com/pawamoy/copier-uv/commit/9a48efdae17f361c18ccf7cb034f224a695aa927) by Timothée Mazzucotelli).
- Add default SVG favicon to my own projects ([61c37ce](https://github.com/pawamoy/copier-uv/commit/61c37ce4b3f7b54b2beafaf02be5f78e58dad127) by Timothée Mazzucotelli).
- Remove Gitter badge ([b0e7ab4](https://github.com/pawamoy/copier-uv/commit/b0e7ab4d04c8500f558b46ae3ad390d863e12ace) by Timothée Mazzucotelli).
- Move assets into subfolder ([147fd2c](https://github.com/pawamoy/copier-uv/commit/147fd2c197b6aa155156e1128623620509382b8c) by Timothée Mazzucotelli).
- Rename CI workflows ([1442cac](https://github.com/pawamoy/copier-uv/commit/1442cac3e27fb543edc998ef87370cf297668bf8) by Timothée Mazzucotelli).
- Use uv instead of Twine to publish ([260bf9e](https://github.com/pawamoy/copier-uv/commit/260bf9e67e8fb1c0cbe89b04b9ee99052326ecd3) by Timothée Mazzucotelli). [Issue-43](https://github.com/pawamoy/copier-uv/issues/43)

## [1.15.7](https://github.com/pawamoy/copier-uv/releases/tag/1.15.7) - 2026-10-20

<small>[Compare with 1.15.6](https://github.com/pawamoy/copier-uv/compare/1.15.6...1.15.7)</small>

### Bug Fixes

- Type with `Generator` instead of `Iterator` ([52a02ea](https://github.com/pawamoy/copier-uv/commit/52a02eac8c4976c1a18005e5813af5a06530a354) by Timothée Mazzucotelli).

## [1.15.6](https://github.com/pawamoy/copier-uv/releases/tag/1.15.6) - 2026-10-20

<small>[Compare with 1.15.5](https://github.com/pawamoy/copier-uv/compare/1.15.5...1.15.6)</small>

### Code Refactoring

- Ignore Ruff's COM812 trailing comma ([6b7e487](https://github.com/pawamoy/copier-uv/commit/6b7e487480582a5a2375a7359708a4bec989fd6b) by Timothée Mazzucotelli).

## [1.15.5](https://github.com/pawamoy/copier-uv/releases/tag/1.15.5) - 2026-10-02

<small>[Compare with 1.15.4](https://github.com/pawamoy/copier-uv/compare/1.15.4...1.15.5)</small>

### Code Refactoring

- Don't warn about encoding in security workflow ([7196e0e](https://github.com/pawamoy/copier-uv/commit/7196e0ea027d0f4d400ffe17da8992202e82e2fa) by Timothée Mazzucotelli).
- Add Python 3.15 trove classifier ([3e90ee1](https://github.com/pawamoy/copier-uv/commit/3e90ee175720c653cd8c24171d00ec1afe97ba81) by Timothée Mazzucotelli).

## [1.15.4](https://github.com/pawamoy/copier-uv/releases/tag/1.15.4) - 2026-10-01

<small>[Compare with 1.15.3](https://github.com/pawamoy/copier-uv/compare/1.15.3...1.15.4)</small>

### Code Refactoring

- Drop support for Python 3.10 ([b4e9e2c](https://github.com/pawamoy/copier-uv/commit/b4e9e2c80dd131631ac3a529d174f829cfd112ea) by Timothée Mazzucotelli).

## [1.15.3](https://github.com/pawamoy/copier-uv/releases/tag/1.15.3) - 2026-09-27

<small>[Compare with 1.15.2](https://github.com/pawamoy/copier-uv/compare/1.15.2...1.15.3)</small>

### Bug Fixes

- Fix release duty again ([8b56d87](https://github.com/pawamoy/copier-uv/commit/8b56d874cc2601d310fa68455ab60d9574c4c932) by Timothée Mazzucotelli).

### Code Refactoring

- Run security checks as part of make check ([e65ec7d](https://github.com/pawamoy/copier-uv/commit/e65ec7da919c84b5290e6cc0877d32fe80944268) by Timothée Mazzucotelli).

## [1.15.2](https://github.com/pawamoy/copier-uv/releases/tag/1.15.2) - 2026-09-26

<small>[Compare with 1.15.1](https://github.com/pawamoy/copier-uv/compare/1.15.1...1.15.2)</small>

### Code Refactoring

- Make git-changelog silent when releasing ([2204125](https://github.com/pawamoy/copier-uv/commit/22041258aabd69a3f306e2c5ed86071056c144ad) by Timothée Mazzucotelli).

## [1.15.1](https://github.com/pawamoy/copier-uv/releases/tag/1.15.1) - 2026-09-26

<small>[Compare with 1.15.0](https://github.com/pawamoy/copier-uv/compare/1.15.0...1.15.1)</small>

### Bug Fixes

- Add ty-ignore comment in gen-credits script ([da278b4](https://github.com/pawamoy/copier-uv/commit/da278b43cf451fea89cb25ae1fa17429ce38048b) by Timothée Mazzucotelli).
- Fix syntax in duties ([a12289b](https://github.com/pawamoy/copier-uv/commit/a12289b06c2aa23c9b9f6957932b70c9c5849c0f) by Timothée Mazzucotelli).

## [1.15.0](https://github.com/pawamoy/copier-uv/releases/tag/1.15.0) - 2026-09-26

<small>[Compare with 1.14.0](https://github.com/pawamoy/copier-uv/compare/1.14.0...1.15.0)</small>

### Features

- Automatically get release version from changelog when publishing ([055c514](https://github.com/pawamoy/copier-uv/commit/055c51452bc078901ed42f761682fa9e57cdf765) by Timothée Mazzucotelli).

## [1.14.0](https://github.com/pawamoy/copier-uv/releases/tag/1.14.0) - 2026-09-12

<small>[Compare with 1.13.2](https://github.com/pawamoy/copier-uv/compare/1.13.2...1.14.0)</small>

### Features

- Get PyPI password/token from configured shell command ([315c4ff](https://github.com/pawamoy/copier-uv/commit/315c4ff145263422810049e85ce434d6b38dab9d) by Timothée Mazzucotelli).

## [1.13.2](https://github.com/pawamoy/copier-uv/releases/tag/1.13.2) - 2026-09-10

<small>[Compare with 1.13.1](https://github.com/pawamoy/copier-uv/compare/1.13.1...1.13.2)</small>

### Code Refactoring

- Enable 'perf' commits in changelog ([1e4239e](https://github.com/pawamoy/copier-uv/commit/1e4239ed1117eb639db646dc0d022aa3a2964de6) by Timothée Mazzucotelli).

## [1.13.1](https://github.com/pawamoy/copier-uv/releases/tag/1.13.1) - 2026-08-29

<small>[Compare with 1.13.0](https://github.com/pawamoy/copier-uv/compare/1.13.0...1.13.1)</small>

### Bug Fixes

- Re-allow sponsors workflow to create PR ([3b5b5ce](https://github.com/pawamoy/copier-uv/commit/3b5b5ce2bcfe821da3c4670766da835e6e5c531e) by Timothée Mazzucotelli).

## [1.13.0](https://github.com/pawamoy/copier-uv/releases/tag/1.13.0) - 2026-08-20

<small>[Compare with 1.12.1](https://github.com/pawamoy/copier-uv/compare/1.12.1...1.13.0)</small>

### Features

- Add security workflow ([eb1261a](https://github.com/pawamoy/copier-uv/commit/eb1261ad729729a7d00a944e44c5e02ca6759adc) by Timothée Mazzucotelli).
- Add security check (uv audit and zizmor) ([3707355](https://github.com/pawamoy/copier-uv/commit/3707355b372853e7135545892f68d3e5330f58ec) by Timothée Mazzucotelli).
- Add `make zed` command to configure Zed ([3901759](https://github.com/pawamoy/copier-uv/commit/3901759632ca63e9d78a1a57968d5b87a4cce37a) by Timothée Mazzucotelli).

### Code Refactoring

- Python 3.15 is not a dev version anymore ([e42edb9](https://github.com/pawamoy/copier-uv/commit/e42edb9b97d2933fae3483cfe1f8c8166ee9a13b) by Timothée Mazzucotelli).
- Add license headers to Python files ([ce5c9f0](https://github.com/pawamoy/copier-uv/commit/ce5c9f031ad86276bd9e51f142fbf56a12ae13c3) by Timothée Mazzucotelli).

## [1.12.1](https://github.com/pawamoy/copier-uv/releases/tag/1.12.1) - 2026-06-06

<small>[Compare with 1.12.0](https://github.com/pawamoy/copier-uv/compare/1.12.0...1.12.1)</small>

### Bug Fixes

- use main branch for edit/view URIs ([0fbb125](https://github.com/pawamoy/copier-uv/commit/0fbb1250c34b48bac36a5ab29573bccd3056143d) by Timothée Mazzucotelli).


## [1.12.0](https://github.com/pawamoy/copier-uv/releases/tag/1.12.0) - 2026-06-05

<small>[Compare with 1.11.15](https://github.com/pawamoy/copier-uv/compare/1.11.15...1.12.0)</small>

### Features

- Add AI policy ([17cd5c2](https://github.com/pawamoy/copier-uv/commit/17cd5c2914986d09042ef140b6a8d803794ac296) by Timothée Mazzucotelli).

### Bug Fixes

- Fix CLI entrypoint (`pkg:main` instead of `pkg.cli:main`) ([be5d3a8](https://github.com/pawamoy/copier-uv/commit/be5d3a8edd51268694e35dd0ac0bb993ae404ac2) by J-M). [Issue-84](https://github.com/pawamoy/copier-uv/issues/84), [PR-85](https://github.com/pawamoy/copier-uv/pull/85)

### Code Refactoring

- Update contributing guidelines ([0905a41](https://github.com/pawamoy/copier-uv/commit/0905a41f46ddb69ad520d71bac710a326eef7075) by Timothée Mazzucotelli).

## [1.11.15](https://github.com/pawamoy/copier-uv/releases/tag/1.11.15) - 2026-03-05

<small>[Compare with 1.11.14](https://github.com/pawamoy/copier-uv/compare/1.11.14...1.11.15)</small>

### Code Refactoring

- Add note about always opening an issue before creating a PR ([d66997c](https://github.com/pawamoy/copier-uv/commit/d66997cbdf86381cae6baf410e3984603d2a73e1) by Timothée Mazzucotelli).
- Add "contributors" to the ISC license copyright holders ([3c27adc](https://github.com/pawamoy/copier-uv/commit/3c27adce725c761916e3da2326a963f304971869) by Timothée Mazzucotelli).

## [1.11.14](https://github.com/pawamoy/copier-uv/releases/tag/1.11.14) - 2026-02-21

<small>[Compare with 1.11.13](https://github.com/pawamoy/copier-uv/compare/1.11.13...1.11.14)</small>

### Bug Fixes

- Paths return .gz suffix, not .tar.gz ([dacaa09](https://github.com/pawamoy/copier-uv/commit/dacaa09d405ee4c498214cec1bf4ce31304937d0) by Timothée Mazzucotelli).

## [1.11.13](https://github.com/pawamoy/copier-uv/releases/tag/1.11.13) - 2026-02-20

<small>[Compare with 1.11.12](https://github.com/pawamoy/copier-uv/compare/1.11.12...1.11.13)</small>

### Code Refactoring

- Enable callouts and magiclink Markdown extensions for docs ([0040152](https://github.com/pawamoy/copier-uv/commit/0040152739e8a65d1cc2440b7c94d85976d9737d) by Timothée Mazzucotelli).

## [1.11.12](https://github.com/pawamoy/copier-uv/releases/tag/1.11.12) - 2026-02-20

<small>[Compare with 1.11.11](https://github.com/pawamoy/copier-uv/compare/1.11.11...1.11.12)</small>

### Bug Fixes

- Fix publish duty (uv adds a gitignore file in the dist folder) ([aff56b8](https://github.com/pawamoy/copier-uv/commit/aff56b8ccacc427a0adb2fe3e9ccff6ebe25a6b3) by Timothée Mazzucotelli).

## [1.11.11](https://github.com/pawamoy/copier-uv/releases/tag/1.11.11) - 2026-02-20

<small>[Compare with 1.11.10](https://github.com/pawamoy/copier-uv/compare/1.11.10...1.11.11)</small>

### Bug Fixes

- Fix build duty (use uv instead of pyproject-build) ([b39a30f](https://github.com/pawamoy/copier-uv/commit/b39a30fb342fb9d9aaa0941d8539d3da5beec796) by Timothée Mazzucotelli).

## [1.11.10](https://github.com/pawamoy/copier-uv/releases/tag/1.11.10) - 2026-02-20

<small>[Compare with 1.11.9](https://github.com/pawamoy/copier-uv/compare/1.11.9...1.11.10)</small>

### Bug Fixes

- Depend on Griffe for API breaking changes duty ([be5c748](https://github.com/pawamoy/copier-uv/commit/be5c74847448b159caabd2fdd00fe21f3784c307) by Timothée Mazzucotelli).

## [1.11.9](https://github.com/pawamoy/copier-uv/releases/tag/1.11.9) - 2026-02-12

<small>[Compare with 1.11.8](https://github.com/pawamoy/copier-uv/compare/1.11.8...1.11.9)</small>

### Code Refactoring

- Support ty's VSCode extension (specify config file) ([43058fb](https://github.com/pawamoy/copier-uv/commit/43058fb554ce5055d14268df92b701d15d82f438) by Timothée Mazzucotelli).

## [1.11.8](https://github.com/pawamoy/copier-uv/releases/tag/1.11.8) - 2026-02-09

<small>[Compare with 1.11.7](https://github.com/pawamoy/copier-uv/compare/1.11.7...1.11.8)</small>

### Bug Fixes

- Fix accent color in slate palette ([aa0cb55](https://github.com/pawamoy/copier-uv/commit/aa0cb55370cde8d3f57e89c1126da6489cc1ece4) by Timothée Mazzucotelli).

## [1.11.7](https://github.com/pawamoy/copier-uv/releases/tag/1.11.7) - 2026-02-09

<small>[Compare with 1.11.6](https://github.com/pawamoy/copier-uv/compare/1.11.6...1.11.7)</small>

### Code Refactoring

- Update code for 3.10 style target ([2a076e8](https://github.com/pawamoy/copier-uv/commit/2a076e8ae58d34c97cd3d251ea89f5e65ff6dad4) by Timothée Mazzucotelli).
- Don't hard-wrap lines in Markdown docs ([184cea2](https://github.com/pawamoy/copier-uv/commit/184cea2b6809a434373ae3455913eb84b6d4e0be) by Timothée Mazzucotelli).
- Update Ruff config (Python target, ignored rules, concise output format) ([2b0ebda](https://github.com/pawamoy/copier-uv/commit/2b0ebda9542ce7cf427eed60f6cd3136608b383f) by Timothée Mazzucotelli).
- Ensure colored output for Ruff and ty ([ffe4dd5](https://github.com/pawamoy/copier-uv/commit/ffe4dd58c30566d1a6d98ae84e4c514b089118ae) by Timothée Mazzucotelli).
- Switch from MkDocs to Zensical ([558c6e9](https://github.com/pawamoy/copier-uv/commit/558c6e9bbf882c323ab646c61de591a88cc4dd4a) by Timothée Mazzucotelli).

## [1.11.6](https://github.com/pawamoy/copier-uv/releases/tag/1.11.6) - 2026-02-05

<small>[Compare with 1.11.5](https://github.com/pawamoy/copier-uv/compare/1.11.5...1.11.6)</small>

### Code Refactoring

- Ignore EM102 lint rule (f-string as exception messages) ([0edf8bf](https://github.com/pawamoy/copier-uv/commit/0edf8bf67bd5f2679a28f5103e2972778f52092c) by Timothée Mazzucotelli).

## [1.11.5](https://github.com/pawamoy/copier-uv/releases/tag/1.11.5) - 2026-02-05

<small>[Compare with 1.11.4](https://github.com/pawamoy/copier-uv/compare/1.11.4...1.11.5)</small>

### Code Refactoring

- Continue on error for CI quality jobs ([d249254](https://github.com/pawamoy/copier-uv/commit/d2492546436d05d760161cf6a5bb3526005942a1) by Timothée Mazzucotelli).

## [1.11.4](https://github.com/pawamoy/copier-uv/releases/tag/1.11.4) - 2026-02-05

<small>[Compare with 1.11.3](https://github.com/pawamoy/copier-uv/compare/1.11.3...1.11.4)</small>

### Bug Fixes

- Use 3.15-dev in GHA ([c75aa14](https://github.com/pawamoy/copier-uv/commit/c75aa144666c9c8cd8ac3eef625680284ee57b49) by Timothée Mazzucotelli).

## [1.11.3](https://github.com/pawamoy/copier-uv/releases/tag/1.11.3) - 2026-02-05

<small>[Compare with 1.11.2](https://github.com/pawamoy/copier-uv/compare/1.11.2...1.11.3)</small>

### Code Refactoring

- Select all Ruff rules ([2189474](https://github.com/pawamoy/copier-uv/commit/218947453e0a07a2eb2d5783ce05b54806816dc0) by Timothée Mazzucotelli).
- Update Python dev version to 3.15 ([e9c68a3](https://github.com/pawamoy/copier-uv/commit/e9c68a3542af4f4792b1b20773d6381841aa1c0e) by Timothée Mazzucotelli).
- Use ty instead of mypy ([cedd137](https://github.com/pawamoy/copier-uv/commit/cedd137f67ce3675f26328343ce876bbb4390ce0) by Timothée Mazzucotelli).

## [1.11.2](https://github.com/pawamoy/copier-uv/releases/tag/1.11.2) - 2025-11-20

<small>[Compare with 1.11.1](https://github.com/pawamoy/copier-uv/compare/1.11.1...1.11.2)</small>

### Code Refactoring

- Stop using mkdocs-material-insiders ([0d015fe](https://github.com/pawamoy/copier-uv/commit/0d015fe2510c0c0ba1ac3c9b51132d127a733569) by Timothée Mazzucotelli).

## [1.11.1](https://github.com/pawamoy/copier-uv/releases/tag/1.11.1) - 2025-11-08

<small>[Compare with 1.11.0](https://github.com/pawamoy/copier-uv/compare/1.11.0...1.11.1)</small>

### Bug Fixes

- Fix tagging commit when signed commits are enabled? ([f1f0950](https://github.com/pawamoy/copier-uv/commit/f1f095096134da1dbd0f1d138303938db7b81405) by Timothée Mazzucotelli).
- Always force docs deployment ([c41b8fe](https://github.com/pawamoy/copier-uv/commit/c41b8fe3e80aef11539191ad903d2b8d3f8419fd) by Timothée Mazzucotelli).

### Code Refactoring

- Remove Insiders-related contents ([79737bf](https://github.com/pawamoy/copier-uv/commit/79737bff38ac2e3d8e0aa98a80a2742627db3506) by Timothée Mazzucotelli).

## [1.11.0](https://github.com/pawamoy/copier-uv/releases/tag/1.11.0) - 2025-10-24

<small>[Compare with 1.10.2](https://github.com/pawamoy/copier-uv/compare/1.10.2...1.11.0)</small>

### Features

- Automate sponsors update in README ([7ab74bd](https://github.com/pawamoy/copier-uv/commit/7ab74bda37e88600207c899fd28fa0f94f335422) by Timothée Mazzucotelli).

### Bug Fixes

- Use specific version of artifact ([91b5c99](https://github.com/pawamoy/copier-uv/commit/91b5c99eb81bcdb826a04cbc7ab61c2042a09552) by Timothée Mazzucotelli).

### Code Refactoring

- Remove match parameter on test duty, since we can pass `-k` directly ([ca104e4](https://github.com/pawamoy/copier-uv/commit/ca104e43275bf60020550c57bcfec92d755a1f11) by Timothée Mazzucotelli).
- Remove support for Python 3.9, add support for Python 3.14, add testing for Python 3.15 ([946ca5a](https://github.com/pawamoy/copier-uv/commit/946ca5a172c51bcd0e64aa93c990327f453a8110) by Timothée Mazzucotelli).
- Use Python 3.13 in non-matrix jobs ([9256040](https://github.com/pawamoy/copier-uv/commit/925604062ba14b901b3791182b3fe260a96ea888) by Timothée Mazzucotelli).
- Upgrade setup-python action to v6 ([86a942d](https://github.com/pawamoy/copier-uv/commit/86a942d8c7ac134d35ef9fc741ce9113fd75e77e) by Timothée Mazzucotelli).

## [1.10.2](https://github.com/pawamoy/copier-uv/releases/tag/1.10.2) - 2025-10-09

<small>[Compare with 1.10.1](https://github.com/pawamoy/copier-uv/compare/1.10.1...1.10.2)</small>

### Bug Fixes

- Fix CI workflow ([4f874da](https://github.com/pawamoy/copier-uv/commit/4f874da228df372601820a32550345b6156947de) by Timothée Mazzucotelli). [Issue-78](https://github.com/pawamoy/copier-uv/issues/78)

## [1.10.1](https://github.com/pawamoy/copier-uv/releases/tag/1.10.1) - 2025-10-09

<small>[Compare with 1.10.0](https://github.com/pawamoy/copier-uv/compare/1.10.0...1.10.1)</small>

### Bug Fixes

- Fix typo in PR template ([b270abc](https://github.com/pawamoy/copier-uv/commit/b270abcd8a4cf25819ac2dbed5de9aa506dfea07) by Timothée Mazzucotelli).

## [1.10.0](https://github.com/pawamoy/copier-uv/releases/tag/1.10.0) - 2025-10-07

<small>[Compare with 1.9.0](https://github.com/pawamoy/copier-uv/compare/1.9.0...1.10.0)</small>

### Features

- Warn on default encoding in `open()` calls ([f41edb4](https://github.com/pawamoy/copier-uv/commit/f41edb4bf2955944f41905db003ceb3414707286) by Bartosz Sławecki). [PR-77](https://github.com/pawamoy/copier-uv/pull/77)
- Run quality CI on matrix ([27ffb20](https://github.com/pawamoy/copier-uv/commit/27ffb20707594ae9e8d3c18cee67b8750cff8b66) by Bartosz Sławecki). [PR-73](https://github.com/pawamoy/copier-uv/pull/73)
- Don't run CI on topic branches without a PR ([0c4f6cd](https://github.com/pawamoy/copier-uv/commit/0c4f6cd4cf5a00e67ec64d61078c8b0cc8891e87) by Bartosz Sławecki). [PR-71](https://github.com/pawamoy/copier-uv/pull/71)
- Cancel no longer useful runs in the same PR ([34b8778](https://github.com/pawamoy/copier-uv/commit/34b8778f63a3986d26a521917658c7057541ab51) by Bartosz Sławecki). [PR-74](https://github.com/pawamoy/copier-uv/pull/74)

### Code Refactoring

- Support light and dark background logos for premium sponsors ([852105a](https://github.com/pawamoy/copier-uv/commit/852105a6c5fc57f456b4f11b44badff9c939c3cc) by Timothée Mazzucotelli).
- Don't fail fast ([bce6109](https://github.com/pawamoy/copier-uv/commit/bce61095c99a0b95f89f0edfa9a2a616580b7084) by Bartosz Sławecki). [PR-75](https://github.com/pawamoy/copier-uv/pull/75)

## [1.9.0](https://github.com/pawamoy/copier-uv/releases/tag/1.9.0) - 2025-09-01

<small>[Compare with 1.8.9](https://github.com/pawamoy/copier-uv/compare/1.8.9...1.9.0)</small>

### Features

- Print file:lineno in API test output ([fce4ee4](https://github.com/pawamoy/copier-uv/commit/fce4ee494b095fdd998f00a695b93580e5518917) by Timothée Mazzucotelli).
- Add pull request template ([5f60cf1](https://github.com/pawamoy/copier-uv/commit/5f60cf1c6b25490c0798e1b3d5e661160f78a993) by Timothée Mazzucotelli).

## [1.8.9](https://github.com/pawamoy/copier-uv/releases/tag/1.8.9) - 2025-08-15

<small>[Compare with 1.8.8](https://github.com/pawamoy/copier-uv/compare/1.8.8...1.8.9)</small>

### Code Refactoring

- Be more resilient to errors in latest (dev) Python version ([898db72](https://github.com/pawamoy/copier-uv/commit/898db72f88f12707452727afcd60701c7f7d433c) by Timothée Mazzucotelli).
- Remove Radicle badge extension (too bothersome, will add badges manually) ([1e2dbfd](https://github.com/pawamoy/copier-uv/commit/1e2dbfdeaa6891d2204ad192bd60e43d702a6d4a) by Timothée Mazzucotelli).

## [1.8.8](https://github.com/pawamoy/copier-uv/releases/tag/1.8.8) - 2025-08-15

<small>[Compare with 1.8.7](https://github.com/pawamoy/copier-uv/compare/1.8.7...1.8.8)</small>

### Code Refactoring

- Debug Radicle ID context hook ([d8069b9](https://github.com/pawamoy/copier-uv/commit/d8069b9990c86dcba61ac88cd09d0d4c1613b1fc) by Timothée Mazzucotelli).

## [1.8.7](https://github.com/pawamoy/copier-uv/releases/tag/1.8.7) - 2025-08-15

<small>[Compare with 1.8.6](https://github.com/pawamoy/copier-uv/compare/1.8.6...1.8.7)</small>

### Code Refactoring

- Take control over the Gitter/Matrix badge's color ([a8f9282](https://github.com/pawamoy/copier-uv/commit/a8f92822ddc4bc607cba12bfbf0de8e99faf3a14) by Timothée Mazzucotelli).
- Add a `rad clone` badge if the repository was `rad init`'d ([ee65aee](https://github.com/pawamoy/copier-uv/commit/ee65aee0375d4a381dbd9e59f4d9b525c9ca5b6b) by Timothée Mazzucotelli).

## [1.8.6](https://github.com/pawamoy/copier-uv/releases/tag/1.8.6) - 2025-07-15

<small>[Compare with 1.8.5](https://github.com/pawamoy/copier-uv/compare/1.8.5...1.8.6)</small>

### Code Refactoring

- Use new package name for extensions ([27c1d8e](https://github.com/pawamoy/copier-uv/commit/27c1d8e8b2e55c2b2c7e78af13c655fa5c5ccb08) by Timothée Mazzucotelli).
- Improve initial output of `make` ([ac0da32](https://github.com/pawamoy/copier-uv/commit/ac0da32484365a593b79b98acf25301704653223) by Timothée Mazzucotelli). [PR-griffe-393](https://github.com/mkdocstrings/griffe/pull/393)

## [1.8.5](https://github.com/pawamoy/copier-uv/releases/tag/1.8.5) - 2025-07-03

<small>[Compare with 1.8.4](https://github.com/pawamoy/copier-uv/compare/1.8.4...1.8.5)</small>

### Code Refactoring

- Ignore Ruff/ty warnings, prepare ty use ([d581cd6](https://github.com/pawamoy/copier-uv/commit/d581cd6164a82c47924e908a6287b4cfde850412) by Timothée Mazzucotelli).

## [1.8.4](https://github.com/pawamoy/copier-uv/releases/tag/1.8.4) - 2025-04-08

<small>[Compare with 1.8.3](https://github.com/pawamoy/copier-uv/compare/1.8.3...1.8.4)</small>

### Code Refactoring

- Format code (new Ruff lints) ([17b874f](https://github.com/pawamoy/copier-uv/commit/17b874f39aecb2400bb2b6a8ed1cc6fb5a92b525) by Timothée Mazzucotelli).

## [1.8.3](https://github.com/pawamoy/copier-uv/releases/tag/1.8.3) - 2025-04-08

<small>[Compare with 1.8.2](https://github.com/pawamoy/copier-uv/compare/1.8.2...1.8.3)</small>

### Code Refactoring

- Update usage of mkdocs-llmstxt ([93ac1bb](https://github.com/pawamoy/copier-uv/commit/93ac1bb40cf161c0200165b30a3c3f3389a8dce3) by Timothée Mazzucotelli).

## [1.8.2](https://github.com/pawamoy/copier-uv/releases/tag/1.8.2) - 2025-03-24

<small>[Compare with 1.8.1](https://github.com/pawamoy/copier-uv/compare/1.8.1...1.8.2)</small>

### Bug Fixes

- Exclude mypy cache folders from sdists ([16011cc](https://github.com/pawamoy/copier-uv/commit/16011cc9c6f3149c03e6c8c3362ecf32160c2bca) by Timothée Mazzucotelli).

## [1.8.1](https://github.com/pawamoy/copier-uv/releases/tag/1.8.1) - 2025-03-13

<small>[Compare with 1.8.0](https://github.com/pawamoy/copier-uv/compare/1.8.0...1.8.1)</small>

### Code Refactoring

- Improve API tests robustness ([65a867c](https://github.com/pawamoy/copier-uv/commit/65a867c77f4f244c10b5def1fa5d75eaefaba6bb) by Timothée Mazzucotelli).

## [1.8.0](https://github.com/pawamoy/copier-uv/releases/tag/1.8.0) - 2025-03-11

<small>[Compare with 1.7.1](https://github.com/pawamoy/copier-uv/compare/1.7.1...1.8.0)</small>

### Features

- Enable backlinks in API docs ([20aba08](https://github.com/pawamoy/copier-uv/commit/20aba086f2bfe7939bedce9d0fa457a19089159a) by Timothée Mazzucotelli).

### Code Refactoring

- Fully enable autorefs for docs ([152924d](https://github.com/pawamoy/copier-uv/commit/152924dcc5b8238f016abe89297a6402ec779bd8) by Timothée Mazzucotelli).
- Simplify API docs (stop using gen-files and literate-nav) ([6d1aec8](https://github.com/pawamoy/copier-uv/commit/6d1aec8c12673b10192903f584d40ddc94741dbf) by Timothée Mazzucotelli).

## [1.7.1](https://github.com/pawamoy/copier-uv/releases/tag/1.7.1) - 2025-03-02

<small>[Compare with 1.7.0](https://github.com/pawamoy/copier-uv/compare/1.7.0...1.7.1)</small>

### Bug Fixes

- Output llms-full.txt, not llms.txt ([2c8b4f8](https://github.com/pawamoy/copier-uv/commit/2c8b4f8d55d7e66d8c14c0ec897828d065969fb5) by Timothée Mazzucotelli).

## [1.7.0](https://github.com/pawamoy/copier-uv/releases/tag/1.7.0) - 2025-03-01

<small>[Compare with 1.6.4](https://github.com/pawamoy/copier-uv/compare/1.6.4...1.7.0)</small>

### Features

- Check legacy code with Yore each time the changelog is updated ([63e4af5](https://github.com/pawamoy/copier-uv/commit/63e4af5bd318c1625e4f51e9a5d24a7b941d7277) by Timothée Mazzucotelli). [Issue-60](https://github.com/pawamoy/copier-uv/issues/60)
- Split dependency-groups in sections ([bae928e](https://github.com/pawamoy/copier-uv/commit/bae928ece555c14ac8eae8e1ad4b7c0d6f98faf0) by Dennis Bücker). [Discussion-58](https://github.com/pawamoy/copier-uv/discussions/58), [PR-59](https://github.com/pawamoy/copier-uv/pull/59)

## [1.6.4](https://github.com/pawamoy/copier-uv/releases/tag/1.6.4) - 2025-02-24

<small>[Compare with 1.6.3](https://github.com/pawamoy/copier-uv/compare/1.6.3...1.6.4)</small>

### Code Refactoring

- Stop depending on Black now that mkdocstrings-python supports Ruff for formatting signatures ([6554451](https://github.com/pawamoy/copier-uv/commit/65544511a65dc075157ee3f3686882108e93ed6d) by Timothée Mazzucotelli).

## [1.6.3](https://github.com/pawamoy/copier-uv/releases/tag/1.6.3) - 2025-02-24

<small>[Compare with 1.6.2](https://github.com/pawamoy/copier-uv/compare/1.6.2...1.6.3)</small>

### Bug Fixes

- Ensure test jobs wait for quality one (for objects inventory artifact to be ready) ([885f204](https://github.com/pawamoy/copier-uv/commit/885f204f5b32b43099193cd2f7cc62e4011f39b0) by Timothée Mazzucotelli).

## [1.6.2](https://github.com/pawamoy/copier-uv/releases/tag/1.6.2) - 2025-02-24

<small>[Compare with 1.6.1](https://github.com/pawamoy/copier-uv/compare/1.6.1...1.6.2)</small>

### Code Refactoring

- Store and download objects inventory in CI, enabling API tests ([a55906c](https://github.com/pawamoy/copier-uv/commit/a55906c88042e454547af8a5ee0e946e3ef57d6e) by Timothée Mazzucotelli).

## [1.6.1](https://github.com/pawamoy/copier-uv/releases/tag/1.6.1) - 2025-02-19

<small>[Compare with 1.6.0](https://github.com/pawamoy/copier-uv/compare/1.6.0...1.6.1)</small>

### Bug Fixes

- Fix license choices in template configuration ([f26c221](https://github.com/pawamoy/copier-uv/commit/f26c22184aa6326f94a6722dc818b7364e8bb8bc) by Timothée Mazzucotelli).

## [1.6.0](https://github.com/pawamoy/copier-uv/releases/tag/1.6.0) - 2025-02-19

<small>[Compare with 1.5.7](https://github.com/pawamoy/copier-uv/compare/1.5.7...1.6.0)</small>

### Features

- Generate /llms.txt docs file ([2000ef6](https://github.com/pawamoy/copier-uv/commit/2000ef688cc75e71140a6acecf9fd918ee9210b6) by Timothée Mazzucotelli). [Issue-49](https://github.com/pawamoy/copier-uv/issues/49)
- Add initial API tests ([997155b](https://github.com/pawamoy/copier-uv/commit/997155b69ba48d397433582127302696c08dbb0e) by Timothée Mazzucotelli).
- Add config to run project, and allow to pass arguments ([bd88519](https://github.com/pawamoy/copier-uv/commit/bd8851921c7105aa523867e7f64a217a562a5a41) by Timothée Mazzucotelli). [Issue-53](https://github.com/pawamoy/copier-uv/issues/53)

### Bug Fixes

- Prevent extension crash with key error ([1d27caf](https://github.com/pawamoy/copier-uv/commit/1d27caf9d79919c1e4d97cb312b19e80bc947d59) by Timothée Mazzucotelli).

### Code Refactoring

- Prevent publishing insiders packages to PyPI ([b51ae0f](https://github.com/pawamoy/copier-uv/commit/b51ae0f48257a83279e97a7adb2c6a240139383b) by Timothée Mazzucotelli). [Issue-44](https://github.com/pawamoy/copier-uv/issues/44)
- Mention `insiders` instead of `pypi-insiders` in docs ([4c8d09e](https://github.com/pawamoy/copier-uv/commit/4c8d09e914b4e88d9522f4aafb37b9aabd22c780) by Timothée Mazzucotelli). [Issue-45](https://github.com/pawamoy/copier-uv/issues/45)
- Write comments, not docstrings in internal modules/scripts ([bedf879](https://github.com/pawamoy/copier-uv/commit/bedf8796b76b215c5d228d6b76f5fa22c7a0eddc) by Timothée Mazzucotelli).
- Use an "internal" layout ([fd500cc](https://github.com/pawamoy/copier-uv/commit/fd500cc25be5b0a169153b08b0715a5c21715f00) by Timothée Mazzucotelli). [Issue-50](https://github.com/pawamoy/copier-uv/issues/50)
- Remove Ko-Fi and Paypal from funding file ([16f0e0e](https://github.com/pawamoy/copier-uv/commit/16f0e0e8e48bbf8ec7ac1864f3bf54271faab9c0) by Timothée Mazzucotelli). [Issue-55](https://github.com/pawamoy/copier-uv/issues/55)
- Update setup-uv action version ([52df1c1](https://github.com/pawamoy/copier-uv/commit/52df1c14eed14bc08a3e5d6cb92112376c44d136) by Timothée Mazzucotelli). [Issue-54](https://github.com/pawamoy/copier-uv/issues/54)
- Enable docs instant preview (link hover) ([59b1229](https://github.com/pawamoy/copier-uv/commit/59b12297d085aeac5d7187c5f2c98e91ce60ba7e) by Timothée Mazzucotelli). [Issue-52](https://github.com/pawamoy/copier-uv/issues/52)
- Rename mkdocstrings-python `import` option to `inventories` ([c56d1cc](https://github.com/pawamoy/copier-uv/commit/c56d1cc58f4fc357582ee4e17885c11f53e5c200) by Timothée Mazzucotelli).
- Enable docs navigation breadcrumbs ([15536d7](https://github.com/pawamoy/copier-uv/commit/15536d76e5482bd4ec9738345142e13e5b91f953) by Timothée Mazzucotelli).
- Rename script that generates API reference ([db1a856](https://github.com/pawamoy/copier-uv/commit/db1a856081b5d0540ad3823cb54299191722c6b7) by Timothée Mazzucotelli).
- Set metadata title in docs pages ([1837a07](https://github.com/pawamoy/copier-uv/commit/1837a07b751964de44631211dbfa7154ec33a547) by Timothée Mazzucotelli).
- Update license templating ([84537c7](https://github.com/pawamoy/copier-uv/commit/84537c7ea157c9f5876f626e4a7d92619348a915) by Timothée Mazzucotelli).
- Update insiders docs now that we better handle beneficiaries ([59bbbb5](https://github.com/pawamoy/copier-uv/commit/59bbbb5334ce0362537e0737df6e38d73f461339) by Timothée Mazzucotelli).

## [1.5.7](https://github.com/pawamoy/copier-uv/releases/tag/1.5.7) - 2025-01-23

<small>[Compare with 1.5.6](https://github.com/pawamoy/copier-uv/compare/1.5.6...1.5.7)</small>

### Bug Fixes

- Preserve symlinks (make -> make.py) ([dab1219](https://github.com/pawamoy/copier-uv/commit/dab12193b3651001e10dab56b0ff72aacfcdf3c7) by Timothée Mazzucotelli).

### Code Refactoring

- Enable Mypy colored output ([c6622f8](https://github.com/pawamoy/copier-uv/commit/c6622f8e1dc2bb94860c1f3ef4dc9305bbc87422) by Timothée Mazzucotelli).

## [1.5.6](https://github.com/pawamoy/copier-uv/releases/tag/1.5.6) - 2024-12-24

<small>[Compare with 1.5.5](https://github.com/pawamoy/copier-uv/compare/1.5.5...1.5.6)</small>

### Code Refactoring

- Fallback onto finding current project version in CHANGELOG.md when Git tags give 0.1 or less ([da5df83](https://github.com/pawamoy/copier-uv/commit/da5df834ce79ff3d7920f914adccc746a4d9e5af) by Timothée Mazzucotelli).

## [1.5.5](https://github.com/pawamoy/copier-uv/releases/tag/1.5.5) - 2024-12-23

<small>[Compare with 1.5.4](https://github.com/pawamoy/copier-uv/compare/1.5.4...1.5.5)</small>

### Bug Fixes

- Ignore constraints on main package (from dependencies), to allow resolving deps in forks/CI ([d644679](https://github.com/pawamoy/copier-uv/commit/d644679a3e6370244f7e7893dfdbd1d776288096) by Timothée Mazzucotelli). [Issue-uv#8148](https://github.com/astral-sh/uv/issues/8148)

### Code Refactoring

- Always disable re-sync when using `uv run` through `make` ([3fe244b](https://github.com/pawamoy/copier-uv/commit/3fe244b9b3540425323024b0def9b715b9648c4f) by Timothée Mazzucotelli).
- Remove default PDM settings from pyproject.toml, use default pth-type editable installs ([d6ef6f8](https://github.com/pawamoy/copier-uv/commit/d6ef6f81b94396a4c4f375ee39228bf5e6d40534) by Timothée Mazzucotelli).

## [1.5.4](https://github.com/pawamoy/copier-uv/releases/tag/1.5.4) - 2024-11-21

<small>[Compare with 1.5.3](https://github.com/pawamoy/copier-uv/compare/1.5.3...1.5.4)</small>

### Code Refactoring

- Declare dev-deps using PEP 735 ([79f05ef](https://github.com/pawamoy/copier-uv/commit/79f05efe32f73c57b44fa9a3bebe9cbf108176b7) by Timothée Mazzucotelli). [Issue-42](https://github.com/pawamoy/copier-uv/issues/42)

## [1.5.3](https://github.com/pawamoy/copier-uv/releases/tag/1.5.3) - 2024-11-11

<small>[Compare with 1.5.2](https://github.com/pawamoy/copier-uv/compare/1.5.2...1.5.3)</small>

### Bug Fixes

- Don't pass `--python python` to uv, which requires a `python` exec in the PATH ([331db66](https://github.com/pawamoy/copier-uv/commit/331db66178682d9f310280a7ead6bd6d6ca3dbf5) by Timothée Mazzucotelli). [Issue-40](https://github.com/pawamoy/copier-uv/issues/40)
- Make it so that linters see the make script ([4989d1e](https://github.com/pawamoy/copier-uv/commit/4989d1e628bac45472ffc6b8deaa2879765cde5c) by Timothée Mazzucotelli).

### Code Refactoring

- Improve experience for Windows users ([ece7662](https://github.com/pawamoy/copier-uv/commit/ece7662adab1408d6206740cece7b9cd2206bd6e) by Blair Conrad). [PR-33](https://github.com/pawamoy/copier-uv/pull/33)

## [1.5.2](https://github.com/pawamoy/copier-uv/releases/tag/1.5.2) - 2024-10-17

<small>[Compare with 1.5.1](https://github.com/pawamoy/copier-uv/compare/1.5.1...1.5.2)</small>

### Bug Fixes

- Also remove Gitpod badge since we removed configuration ([65cc91a](https://github.com/pawamoy/copier-uv/commit/65cc91a26231944e8cfd338ff2fca1d6b9db4d7f) by Timothée Mazzucotelli).
- Only add `force` parameter to docs-deploy duty when insiders is enabled ([8df12ae](https://github.com/pawamoy/copier-uv/commit/8df12ae770ffee8f2966fa8aae41e01125c6250e) by Timothée Mazzucotelli).

## [1.5.1](https://github.com/pawamoy/copier-uv/releases/tag/1.5.1) - 2024-10-12

<small>[Compare with 1.5.0](https://github.com/pawamoy/copier-uv/compare/1.5.0...1.5.1)</small>

### Bug Fixes

- Always fetch the whole Git history, needed to build the current project in non-editable mode with an up-to-date version ([f52522e](https://github.com/pawamoy/copier-uv/commit/f52522e0d611f6d4fb5d8c8b8c16925b651ad700) by Timothée Mazzucotelli).

## [1.5.0](https://github.com/pawamoy/copier-uv/releases/tag/1.5.0) - 2024-10-12

<small>[Compare with 1.4.8](https://github.com/pawamoy/copier-uv/compare/1.4.8...1.5.0)</small>

### Features

- Allow forcing docs deployment ([b8f0b63](https://github.com/pawamoy/copier-uv/commit/b8f0b636355151e0b14edf58de688884f789c513) by Timothée Mazzucotelli).

## [1.4.8](https://github.com/pawamoy/copier-uv/releases/tag/1.4.8) - 2024-10-11

<small>[Compare with 1.4.7](https://github.com/pawamoy/copier-uv/compare/1.4.7...1.4.8)</small>

### Code Refactoring

- Enable PyO3 ABI3 forward compatibility when installing deps ([c391679](https://github.com/pawamoy/copier-uv/commit/c39167913b4493bc951b2d2c693a7efcc2af1834) by Timothée Mazzucotelli).

## [1.4.7](https://github.com/pawamoy/copier-uv/releases/tag/1.4.7) - 2024-10-11

<small>[Compare with 1.4.6](https://github.com/pawamoy/copier-uv/compare/1.4.6...1.4.7)</small>

### Code Refactoring

- Drop support for Python 3.8, start testing on Python 3.14 ([f24adfe](https://github.com/pawamoy/copier-uv/commit/f24adfe8209db336526b8a819088ff40fdc88a27) by Timothée Mazzucotelli).
- Use newest uv features, `uv run --no-sync` and `uv sync --no-editable` ([ad2ab81](https://github.com/pawamoy/copier-uv/commit/ad2ab8145193affc6442dd36aa8e6867cb234c3e) by Timothée Mazzucotelli).
- More uses of uv in docs ([0e3300e](https://github.com/pawamoy/copier-uv/commit/0e3300ec0f4c28546fbce52e34fc7e8d11bba28d) by Timothée Mazzucotelli).
- Remove GitPod configuration ([977fe75](https://github.com/pawamoy/copier-uv/commit/977fe754314039c1774d996d91baf0b409dc0237) by Timothée Mazzucotelli).

## [1.4.6](https://github.com/pawamoy/copier-uv/releases/tag/1.4.6) - 2024-10-07

<small>[Compare with 1.4.5](https://github.com/pawamoy/copier-uv/compare/1.4.5...1.4.6)</small>

### Bug Fixes

- Use uv to fix pip installs breaking system Python in GHA ([b86d3e9](https://github.com/pawamoy/copier-uv/commit/b86d3e99c34224a5203ac295b34deaa12d85fba2) by Timothée Mazzucotelli).

## [1.4.5](https://github.com/pawamoy/copier-uv/releases/tag/1.4.5) - 2024-09-27

<small>[Compare with 1.4.4](https://github.com/pawamoy/copier-uv/compare/1.4.4...1.4.5)</small>

### Bug Fixes

- Fix make help message indentation ([addb51e](https://github.com/pawamoy/copier-uv/commit/addb51ed8daaeb19d40cd02665f8fc68bb02f4b8) by Timothée Mazzucotelli).
- Invalidate uv cache based on pyproject.toml ([b78ce88](https://github.com/pawamoy/copier-uv/commit/b78ce880c56b3e346d5b414bda89ac4a8cd22335) by Timothée Mazzucotelli).

## [1.4.4](https://github.com/pawamoy/copier-uv/releases/tag/1.4.4) - 2024-09-27

<small>[Compare with 1.4.3](https://github.com/pawamoy/copier-uv/compare/1.4.3...1.4.4)</small>

### Code Refactoring

- Upgrade setup-uv action version ([cc2c350](https://github.com/pawamoy/copier-uv/commit/cc2c350d6f2c42025ed84afa5740a767ff82510b) by Timothée Mazzucotelli).

## [1.4.3](https://github.com/pawamoy/copier-uv/releases/tag/1.4.3) - 2024-09-27

<small>[Compare with 1.4.2](https://github.com/pawamoy/copier-uv/compare/1.4.2...1.4.3)</small>

### Code Refactoring

- Upgrade gh-release action version ([d26e9fa](https://github.com/pawamoy/copier-uv/commit/d26e9fa99f715e41642d26a32403fc934da4391d) by Timothée Mazzucotelli).

## [1.4.2](https://github.com/pawamoy/copier-uv/releases/tag/1.4.2) - 2024-09-27

<small>[Compare with 1.4.1](https://github.com/pawamoy/copier-uv/compare/1.4.1...1.4.2)</small>

### Bug Fixes

- Better flush help message for make script ([fb2d373](https://github.com/pawamoy/copier-uv/commit/fb2d373b217c1d3c216b01f82e3db5c2f1542558) by Timothée Mazzucotelli).
- Better handle `gh` command error (when fetching "Documentation" category ID for discussions) ([896dfb3](https://github.com/pawamoy/copier-uv/commit/896dfb39ea6710b3965fd3162fa9b621f916d166) by Timothée Mazzucotelli).

### Code Refactoring

- Update ci and release workflows ([4692788](https://github.com/pawamoy/copier-uv/commit/46927885db4aad4658802707d1f34a129633b83e) by Timothée Mazzucotelli).

## [1.4.1](https://github.com/pawamoy/copier-uv/releases/tag/1.4.1) - 2024-09-05

<small>[Compare with 1.4.0](https://github.com/pawamoy/copier-uv/compare/1.4.0...1.4.1)</small>

### Bug Fixes

- Disallow overrides when getting Git remote in docs-deploy duty ([cb0135b](https://github.com/pawamoy/copier-uv/commit/cb0135bf5bc80768fea17366efba35293c60ba93) by Timothée Mazzucotelli).

### Code Refactoring

- Improve clean command ([d4dfab7](https://github.com/pawamoy/copier-uv/commit/d4dfab790dee59c335ac8907afd468a2cddd0169) by Timothée Mazzucotelli).
- Enable Git revision date docs plugin, remove Git committers plugin (vendor lock-in, requires GitHub token) ([c4907eb](https://github.com/pawamoy/copier-uv/commit/c4907eb96914914314bedf55d300179a790b827a) by Timothée Mazzucotelli).
- Don't show source code in docs when insiders ([5c57d92](https://github.com/pawamoy/copier-uv/commit/5c57d9213b22e3cebec01d3557ea779695bd50da) by Timothée Mazzucotelli).
- Clean up `check` duty (pre tasks) ([2e4dd5b](https://github.com/pawamoy/copier-uv/commit/2e4dd5b65ff49e45a6123a701ae572a6a15041aa) by Timothée Mazzucotelli).
- Use higher-level uv commands ([bf3c328](https://github.com/pawamoy/copier-uv/commit/bf3c328b8aefa1b5e33bb3bf55ff0039c9a436b1) by Timothée Mazzucotelli).

## [1.4.0](https://github.com/pawamoy/copier-uv/releases/tag/1.4.0) - 2024-07-04

<small>[Compare with 1.3.0](https://github.com/pawamoy/copier-uv/compare/1.3.0...1.4.0)</small>

### Features

- Add feedback system using Giscus ([a69ab13](https://github.com/pawamoy/copier-uv/commit/a69ab13feddbe7fb6f12f3b1d93dda18ecedef30) by Timothée Mazzucotelli).

### Code Refactoring

- Rephrase annoucement ([bc48d13](https://github.com/pawamoy/copier-uv/commit/bc48d139e806d656674848cb0e174902e8f0174d) by Timothée Mazzucotelli).
- Add note about lower sponsorships ([6a2d804](https://github.com/pawamoy/copier-uv/commit/6a2d8042ed48cba6f763a040e53ba8135b148d16) by Timothée Mazzucotelli).

## [1.3.0](https://github.com/pawamoy/copier-uv/releases/tag/1.3.0) - 2024-06-26

<small>[Compare with 1.2.11](https://github.com/pawamoy/copier-uv/compare/1.2.11...1.3.0)</small>

### Features

- Add docs update and change request issue templates ([8f41407](https://github.com/pawamoy/copier-uv/commit/8f41407d7cb626ff00e9269c62c287628f67ae5c) by Timothée Mazzucotelli). [Issue-27](https://github.com/pawamoy/copier-uv/issues/27)

### Bug Fixes

- Fix make script to be compatible with Python < 3.10 ([795f39f](https://github.com/pawamoy/copier-uv/commit/795f39f42a51a9ecb8c316e8dc5546a56e4e2f8f) by Timothée Mazzucotelli).
- Update contributing docs (mention `make` script instead of Makefile) ([7e76e47](https://github.com/pawamoy/copier-uv/commit/7e76e47fed603703b0fd6868dca4b318cb0c585c) by Timothée Mazzucotelli). [Issue-28](https://github.com/pawamoy/copier-uv/issues/28)

## [1.2.11](https://github.com/pawamoy/copier-uv/releases/tag/1.2.11) - 2024-06-26

<small>[Compare with 1.2.10](https://github.com/pawamoy/copier-uv/compare/1.2.10...1.2.11)</small>

### Bug Fixes

- Make sure to print errors in case of failure of `make` command ([54696f3](https://github.com/pawamoy/copier-uv/commit/54696f3ced18fee3b6d7262989f9f97b5d2218ea) by Timothée Mazzucotelli). [Issue-26](https://github.com/pawamoy/copier-uv/issues/26)
- Make sure `setup` returns non-0 exit code when uv fails to resolve dependencies ([ba5c4dc](https://github.com/pawamoy/copier-uv/commit/ba5c4dcc8128afa06abd1d2c679c263e4761fd59) by Timothée Mazzucotelli).
- Fix Twine dependency (5.1 has been yanked) ([e022917](https://github.com/pawamoy/copier-uv/commit/e022917f40db2e82c07f5b4a3e2eb31f947c48a6) by Timothée Mazzucotelli).

## [1.2.10](https://github.com/pawamoy/copier-uv/releases/tag/1.2.10) - 2024-06-18

<small>[Compare with 1.2.9](https://github.com/pawamoy/copier-uv/compare/1.2.9...1.2.10)</small>

### Code Refactoring

- Include almost everything in source distributions, to help system packagers ([064ffb0](https://github.com/pawamoy/copier-uv/commit/064ffb06b5f0e2039987116e443f67cf877965d1) by Timothée Mazzucotelli).

## [1.2.9](https://github.com/pawamoy/copier-uv/releases/tag/1.2.9) - 2024-06-14

<small>[Compare with 1.2.8](https://github.com/pawamoy/copier-uv/compare/1.2.8...1.2.9)</small>

### Bug Fixes

- Re-include tests folder in source distributions ([3d9a7e1](https://github.com/pawamoy/copier-uv/commit/3d9a7e17167294ee43673cafa615931614240235) by Timothée Mazzucotelli).

## [1.2.8](https://github.com/pawamoy/copier-uv/releases/tag/1.2.8) - 2024-05-24

<small>[Compare with 1.2.7](https://github.com/pawamoy/copier-uv/compare/1.2.7...1.2.8)</small>

### Bug Fixes

- Fix calling tasks from actual Makefile ([30d3bc9](https://github.com/pawamoy/copier-uv/commit/30d3bc91d01d59d7b0ef10b7a5a3f77bd64543a2) by Timothée Mazzucotelli).

## [1.2.7](https://github.com/pawamoy/copier-uv/releases/tag/1.2.7) - 2024-05-23

<small>[Compare with 1.2.6](https://github.com/pawamoy/copier-uv/compare/1.2.6...1.2.7)</small>

### Code Refactoring

- Rename `cov` duty to `coverage` (keep `cov` as alias) ([0bb541b](https://github.com/pawamoy/copier-uv/commit/0bb541bd5910b0fdaf8018fd0a7b3fda563958b8) by Timothée Mazzucotelli).
- Format make script again, add docstrings and type annotations ([e754b45](https://github.com/pawamoy/copier-uv/commit/e754b455c54fe61925d046e16a50ef8580e75eb5) by Timothée Mazzucotelli).

## [1.2.6](https://github.com/pawamoy/copier-uv/releases/tag/1.2.6) - 2024-05-23

<small>[Compare with 1.2.5](https://github.com/pawamoy/copier-uv/compare/1.2.5...1.2.6)</small>

### Code Refactoring

- Reformat make script ([734f664](https://github.com/pawamoy/copier-uv/commit/734f6641dc360a04e19e00dfc090778eb66d9f2c) by Timothée Mazzucotelli).

## [1.2.5](https://github.com/pawamoy/copier-uv/releases/tag/1.2.5) - 2024-05-23

<small>[Compare with 1.2.4](https://github.com/pawamoy/copier-uv/compare/1.2.4...1.2.5)</small>

### Code Refactoring

- Remove pip self-hosted solution from insiders installation docs ([1743f52](https://github.com/pawamoy/copier-uv/commit/1743f521db021a345107f4f3f865d0ad2f1d5817) by Timothée Mazzucotelli).
- Rewrite make script in Python ([67fcd8b](https://github.com/pawamoy/copier-uv/commit/67fcd8bc08943dc437b7e0aa072786e88a0882ea) by Timothée Mazzucotelli).
- Rewrite duties using the new duty "tools" ([7d5a690](https://github.com/pawamoy/copier-uv/commit/7d5a690306c77772370f5715478d3f9d1f1a9cd9) by Timothée Mazzucotelli).
- Clean up pytest config ([1151e7d](https://github.com/pawamoy/copier-uv/commit/1151e7dd9f627d431116f5620e219239b8649107) by Timothée Mazzucotelli).
- Upgrade minimum versions of dev-deps ([b1622e9](https://github.com/pawamoy/copier-uv/commit/b1622e9f3ae3464dfb01dc1de73afa6312015626) by Timothée Mazzucotelli).
- Remove check-dependencies task for now ([618922f](https://github.com/pawamoy/copier-uv/commit/618922fe21e745d2ef121aaf8032352118d09429) by Timothée Mazzucotelli).

## [1.2.4](https://github.com/pawamoy/copier-uv/releases/tag/1.2.4) - 2024-04-26

<small>[Compare with 1.2.3](https://github.com/pawamoy/copier-uv/compare/1.2.3...1.2.4)</small>

### Bug Fixes

- Super final ultimate fix for publish duty ([f888d9f](https://github.com/pawamoy/copier-uv/commit/f888d9fc312dbdc3fb51227de2cc3d11191bd8b9) by Timothée Mazzucotelli).

## [1.2.3](https://github.com/pawamoy/copier-uv/releases/tag/1.2.3) - 2024-04-26

<small>[Compare with 1.2.2](https://github.com/pawamoy/copier-uv/compare/1.2.2...1.2.3)</small>

### Bug Fixes

- Further fixes to release/publish duties ([263580a](https://github.com/pawamoy/copier-uv/commit/263580a69cb725e0bf927c6cda5598f372087b73) by Timothée Mazzucotelli).

## [1.2.2](https://github.com/pawamoy/copier-uv/releases/tag/1.2.2) - 2024-04-26

<small>[Compare with 1.2.1](https://github.com/pawamoy/copier-uv/compare/1.2.1...1.2.2)</small>

### Bug Fixes

- Don't use modern annotations as duty fails evaluating them on Python 3.8 and 3.9 ([4cd01f9](https://github.com/pawamoy/copier-uv/commit/4cd01f9d6e5f4f866dc1b3ffe8f7f39ab407e2ba) by Timothée Mazzucotelli).

## [1.2.1](https://github.com/pawamoy/copier-uv/releases/tag/1.2.1) - 2024-04-26

<small>[Compare with 1.2.0](https://github.com/pawamoy/copier-uv/compare/1.2.0...1.2.1)</small>

### Bug Fixes

- Only print available tasks if venvs are setup ([0c65bdf](https://github.com/pawamoy/copier-uv/commit/0c65bdf186498fc701162d37a2029aba5760b867) by Timothée Mazzucotelli).
- Fix build and publish duties ([27eb549](https://github.com/pawamoy/copier-uv/commit/27eb5490128131c6681d4bb15d84950f8d971296) by Timothée Mazzucotelli).

## [1.2.0](https://github.com/pawamoy/copier-uv/releases/tag/1.2.0) - 2024-04-26

<small>[Compare with 1.1.0](https://github.com/pawamoy/copier-uv/compare/1.1.0...1.2.0)</small>

### Features

- Add `build` and `publish` duties ([5b4e70a](https://github.com/pawamoy/copier-uv/commit/5b4e70aac58c6633f4546a0784aedbe32f0e9576) by Timothée Mazzucotelli).
- Allow passing a `bump` value to the changelog duty ([2a1e535](https://github.com/pawamoy/copier-uv/commit/2a1e535818ddc990f7320277e77f1f3a06056a59) by Timothée Mazzucotelli).
- Allow passing release version interactively ([6839286](https://github.com/pawamoy/copier-uv/commit/6839286cf868a3bebcc91c4e62f8942c4c0496c3) by Timothée Mazzucotelli).
- All `allrun` and `3.x` commands to make script ([25c7e1b](https://github.com/pawamoy/copier-uv/commit/25c7e1b05ff12dfaf17074bdddb46ce222f027ab) by Timothée Mazzucotelli). [Issue-12](https://github.com/pawamoy/copier-uv/issues/12)
- Run tests with direct dependencies resolved to their lowest version ([339e2c6](https://github.com/pawamoy/copier-uv/commit/339e2c64c2ce542eff513324d7ab2100f816548f) by Timothée Mazzucotelli). [Issue-22](https://github.com/pawamoy/copier-uv/issues/22)

### Bug Fixes

- Don't include current project in credits ([77ae955](https://github.com/pawamoy/copier-uv/commit/77ae955bde1f5816eb6f2d83a0d5645643b33dfc) by Timothée Mazzucotelli). [Issue-18](https://github.com/pawamoy/copier-uv/issues/18)
- Fix parsing options in make scripts ([4dbb47c](https://github.com/pawamoy/copier-uv/commit/4dbb47cf0c308b4a2b405ed7300dbbf5523b0df5) by Timothée Mazzucotelli). [Issue-21](https://github.com/pawamoy/copier-uv/issues/21)

### Code Refactoring

- Prepare inclusion of manpages when building dists ([0a1151c](https://github.com/pawamoy/copier-uv/commit/0a1151caa2212ab1004db26766d25790f11d0d49) by Timothée Mazzucotelli).
- Use PEP 440 versioning scheme for changelog ([3f3a3c6](https://github.com/pawamoy/copier-uv/commit/3f3a3c6581278af39ca25ff6a53b27b7391e3000) by Timothée Mazzucotelli).
- Transform non Python tasks into make commands ([1b29786](https://github.com/pawamoy/copier-uv/commit/1b297864602c193c836603b9e90cd8c92ff75840) by Timothée Mazzucotelli).
- Sort credits case-insensitively ([459caf0](https://github.com/pawamoy/copier-uv/commit/459caf09e3709523cc0170823652be5a96777e34) by Timothée Mazzucotelli). [Issue-10](https://github.com/pawamoy/copier-uv/issues/10)
- Improve dev-deps, improve credits script ([c199b30](https://github.com/pawamoy/copier-uv/commit/c199b3049469b463299b42fac68299a77bd9fad8) by Timothée Mazzucotelli).
- Update badges ([5dba46f](https://github.com/pawamoy/copier-uv/commit/5dba46fa15cf04ad28b733bf1d61152e5166217a) by Timothée Mazzucotelli). [Issue-13](https://github.com/pawamoy/copier-uv/issues/13)
- Use current color for autorefs arrows ([f5e8745](https://github.com/pawamoy/copier-uv/commit/f5e8745879186c03bbe623f8347fb0580951c7c8) by Timothée Mazzucotelli). [Issue-19](https://github.com/pawamoy/copier-uv/issues/19)
- Add front-matter title to auto-generated reference pages ([8f33202](https://github.com/pawamoy/copier-uv/commit/8f33202840ea561f39ae7ab567eed8c8098baef0) by Timothée Mazzucotelli). [Issue-20](https://github.com/pawamoy/copier-uv/issues/20)
- Test on Python 3.13 ([e7806d9](https://github.com/pawamoy/copier-uv/commit/e7806d9e0358351496c1a9759c5d5f7d393744aa) by Timothée Mazzucotelli). [Issue-23](https://github.com/pawamoy/copier-uv/issues/23)
- uv is now able to install unnamed projects ([647579a](https://github.com/pawamoy/copier-uv/commit/647579a3cf33a42d373b86d35892b730ce70bdb6) by Timothée Mazzucotelli).

## [1.1.0](https://github.com/pawamoy/copier-uv/releases/tag/1.1.0) - 2024-03-19

<small>[Compare with 1.0.8](https://github.com/pawamoy/copier-uv/compare/1.0.8...1.1.0)</small>

### Features

- Add Python interpreter path to debug information ([9ab5feb](https://github.com/pawamoy/copier-uv/commit/9ab5feb3455302c0384a7c7ed42490e23fff10f1) by Timothée Mazzucotelli). [Issue-1](https://github.com/pawamoy/copier-uv/issues/1)
- Add Polar to funding file ([9e6c75f](https://github.com/pawamoy/copier-uv/commit/9e6c75f491725cb78626e3bf64bd78234f7bc4c8) by Timothée Mazzucotelli). [Issue-3](https://github.com/pawamoy/copier-uv/issues/3)

### Bug Fixes

- Fix issues with credits generation ([7384022](https://github.com/pawamoy/copier-uv/commit/73840229fc5be3106a71354e33a910b1e996161c) by Timothée Mazzucotelli). [Issue-4](https://github.com/pawamoy/copier-uv/issues/4)
- Correctly exclude fixtures from Ruff ([2dcda18](https://github.com/pawamoy/copier-uv/commit/2dcda18c230c0584a24e54fdf6098c4559716800) by Timothée Mazzucotelli). [Issue-6](https://github.com/pawamoy/copier-uv/issues/6)

### Code Refactoring

- Improve .gitignore and clean duty ([0590438](https://github.com/pawamoy/copier-uv/commit/0590438d94757ba2e672908cafdb0d0fef4aca96) by Timothée Mazzucotelli). [Issue-5](https://github.com/pawamoy/copier-uv/issues/5)
- Handle local/CI installation in `make setup` ([bddbbba](https://github.com/pawamoy/copier-uv/commit/bddbbbaf5915c60e35370dfa1316633ba802e980) by Timothée Mazzucotelli). [Issue-8](https://github.com/pawamoy/copier-uv/issues/8)
- Don't install pip, wheel and setuptools in venvs ([e423892](https://github.com/pawamoy/copier-uv/commit/e4238920184c5ba337adbbe3e0cf5ada44cd26c5) by Timothée Mazzucotelli). [Issue-9](https://github.com/pawamoy/copier-uv/issues/9)

## [1.0.8](https://github.com/pawamoy/copier-uv/releases/tag/1.0.8) - 2024-03-13

<small>[Compare with 1.0.7](https://github.com/pawamoy/copier-uv/compare/1.0.7...1.0.8)</small>

### Bug Fixes

- Remove prefix from completed goals HTML ids ([3e1d865](https://github.com/pawamoy/copier-uv/commit/3e1d865c27c48fb760a96928055e64460dcab765) by Timothée Mazzucotelli).

### Code Refactoring

- Link to global goal when there are no features ([fe6c538](https://github.com/pawamoy/copier-uv/commit/fe6c5382672f7c57b50de091c0af6aca9d4ffdfc) by Timothée Mazzucotelli).
- Prepare goal names ([fe89ca7](https://github.com/pawamoy/copier-uv/commit/fe89ca781f3c9758b61573cb5490183fd0661b13) by Timothée Mazzucotelli).

## [1.0.7](https://github.com/pawamoy/copier-uv/releases/tag/1.0.7) - 2024-03-13

<small>[Compare with 1.0.6](https://github.com/pawamoy/copier-uv/compare/1.0.6...1.0.7)</small>

### Code Refactoring

- Update premium sponsors display ([aabb40a](https://github.com/pawamoy/copier-uv/commit/aabb40aa4bae70b7b431f8857069e3a4ddc37fbc) by Timothée Mazzucotelli).

## [1.0.6](https://github.com/pawamoy/copier-uv/releases/tag/1.0.6) - 2024-03-02

<small>[Compare with 1.0.5](https://github.com/pawamoy/copier-uv/compare/1.0.5...1.0.6)</small>

### Code Refactoring

- Improve Insiders features paragraph ([8179314](https://github.com/pawamoy/copier-uv/commit/81793149195d112676c9b222510655f37955d6c9) by Timothée Mazzucotelli).

## [1.0.5](https://github.com/pawamoy/copier-uv/releases/tag/1.0.5) - 2024-02-29

<small>[Compare with 1.0.4](https://github.com/pawamoy/copier-uv/compare/1.0.4...1.0.5)</small>

### Bug Fixes

- Fix view/edit URIs in docs ([8fdf5dd](https://github.com/pawamoy/copier-uv/commit/8fdf5dd1192f5a868eb484e5bbc020e9c9b1d16a) by Timothée Mazzucotelli).

## [1.0.4](https://github.com/pawamoy/copier-uv/releases/tag/1.0.4) - 2024-02-28

<small>[Compare with 1.0.3](https://github.com/pawamoy/copier-uv/compare/1.0.3...1.0.4)</small>

### Bug Fixes

- I AM SO ANNOYED BY THIS OS ([2c5beb4](https://github.com/pawamoy/copier-uv/commit/2c5beb4f341f510ebb7d04ab29a02cf99c46195e) by Timothée Mazzucotelli).
- Fix dependencies installation in CI ([af33aab](https://github.com/pawamoy/copier-uv/commit/af33aabbbf75e8f76e05b82d20f8ac3f4cbb51aa) by Timothée Mazzucotelli).

## [1.0.3](https://github.com/pawamoy/copier-uv/releases/tag/1.0.3) - 2024-02-28

<small>[Compare with 1.0.2](https://github.com/pawamoy/copier-uv/compare/1.0.2...1.0.3)</small>

### Bug Fixes

- Fix parsing options now that the script exits on errors ([c800738](https://github.com/pawamoy/copier-uv/commit/c8007383ecfbb8edb54af31d54a0e136c82cb758) by Timothée Mazzucotelli).

## [1.0.2](https://github.com/pawamoy/copier-uv/releases/tag/1.0.2) - 2024-02-28

<small>[Compare with 1.0.1](https://github.com/pawamoy/copier-uv/compare/1.0.1...1.0.2)</small>

### Bug Fixes

- Fix uv install and credits again ([7ce4e3b](https://github.com/pawamoy/copier-uv/commit/7ce4e3b56c678637acc030655b13d6a87b30f0bd) by Timothée Mazzucotelli).

## [1.0.1](https://github.com/pawamoy/copier-uv/releases/tag/1.0.1) - 2024-02-28

<small>[Compare with 1.0.0](https://github.com/pawamoy/copier-uv/compare/1.0.0...1.0.1)</small>

### Bug Fixes

- Fix credits generation, preventing dev-deps to appear as runtime ones ([dfa6ed4](https://github.com/pawamoy/copier-uv/commit/dfa6ed40ab7caaa7aa475d6d48f3fbbaf8c32b38) by Timothée Mazzucotelli).
- Fix re-installation of deps ([ace356a](https://github.com/pawamoy/copier-uv/commit/ace356a0cea6bf6d074af8a8bbe35e846661abf0) by Timothée Mazzucotelli).

### Code Refactoring

- Update Ruff config file ([71713de](https://github.com/pawamoy/copier-uv/commit/71713defd32eb6e8597c90279fe23171a470c2e8) by Timothée Mazzucotelli).
- Clean up config files ([a9d58ac](https://github.com/pawamoy/copier-uv/commit/a9d58ac5a39ea043605d060e4863e6c36bbc0f8a) by Timothée Mazzucotelli).

## [1.0.0](https://github.com/pawamoy/copier-uv/releases/tag/1.0.0) - 2024-02-19

<small>[Compare with first commit](https://github.com/pawamoy/copier-uv/compare/ad5932b04cecfcc6e6d1311f10082289cbc6ed76...1.0.0)</small>

### Features

- Make it work with uv ([469fc45](https://github.com/pawamoy/copier-uv/commit/469fc459f04786c0064d746e778ef799e9a9eabc) by Timothée Mazzucotelli).
- Fork from [Copier PDM v1.2.3](https://pawamoy.github.io/copier-pdm/changelog/#123-2024-02-11)
