# Changelog

All notable changes to this project will be documented in this file. See [standard-version](https://github.com/conventional-changelog/standard-version) for commit guidelines.

## [1.0.0](https://github.com/oleg-putseiko/gesture-control/compare/v1.0.0-canary.3...v1.0.0) (2026-04-12)


### 📝 Documentation

* **security:** describe security policy ([491e7c7](https://github.com/oleg-putseiko/gesture-control/commit/491e7c79695426ca835745f982e8ba9f0fcf7085))

## 1.0.0-canary.2 (2026-04-11)


### 🎨 Style & Cleanup

* **commitlint:** configure commitlint ([b9c3feb](https://github.com/oleg-putseiko/gesture-control/commit/b9c3feb43fbd2e139851978e9597ed2304c2dee8))
* **editor:** configure an editor ([627a427](https://github.com/oleg-putseiko/gesture-control/commit/627a427a9f310e3bf097a83c2651bd04a0ec4255))
* **husky:** configure husky hooks ([82fc97a](https://github.com/oleg-putseiko/gesture-control/commit/82fc97a55c70762ff3f8c7b90dc9089e10e77211))
* **prettier:** configure prettier ([15acd7d](https://github.com/oleg-putseiko/gesture-control/commit/15acd7dcbb49e162c33fc551ef9ec3ee60e9f5b4))
* **ruff:** apply ruff format rules to the plugin template ([62c8c53](https://github.com/oleg-putseiko/gesture-control/commit/62c8c53ab42d6ec63780d8b19f74da9013dbabb0))


### 🐞 Bug Fixes

* **package:** amend access to a python environment when starting the application ([474ba79](https://github.com/oleg-putseiko/gesture-control/commit/474ba790b0e611bddaad2be3a844e4925dfaf0dc))
* **plugin:** amend matching a plugin condition ([63c9467](https://github.com/oleg-putseiko/gesture-control/commit/63c94673b80ad05acc9346df24b0469c58f1e919))
* **swipe:** swap the behavior of the right and left swipe plugins ([fc38c9d](https://github.com/oleg-putseiko/gesture-control/commit/fc38c9dbe2f56c239d9929eb934183d7991d9500))
* **swipe:** swap the gestures of the next and prev media plugins ([ba885b7](https://github.com/oleg-putseiko/gesture-control/commit/ba885b7fba880bb045e9a2c11c8a7e215f8c8483))


### 🔄 Refactoring

* **plugin:** move plugin settings into a manifest variable ([76aabcf](https://github.com/oleg-putseiko/gesture-control/commit/76aabcfd398efe61e833605fc6a0a9a3930116fd))
* **plugins:** move plugin registry methods to a separate class ([af1cb8f](https://github.com/oleg-putseiko/gesture-control/commit/af1cb8f1da0163d8e7e797c67bd7c4d86c73fe9c))
* **plugins:** move the plugins directory into the root directory ([8a572b8](https://github.com/oleg-putseiko/gesture-control/commit/8a572b87d73c00efd58addc7894ca29cf92a5299))
* **plugins:** rename the system swipe down/up plugins to page down/up ([8fc05e0](https://github.com/oleg-putseiko/gesture-control/commit/8fc05e0038e14ffcc1a77e55c2a93884ad4bc12e))


### 📝 Documentation

* **code-of-conduct:** describe code of conduct ([804ce20](https://github.com/oleg-putseiko/gesture-control/commit/804ce2013ccc93b947e10d62c946bd3e0e85976e))
* **license:** add a license file ([ed794d0](https://github.com/oleg-putseiko/gesture-control/commit/ed794d089d61266c5f80eb6a7aa5f908697cd9db))
* **readme:** describe base gesture plugins in the root README.md file ([2240cb6](https://github.com/oleg-putseiko/gesture-control/commit/2240cb6707b9ea9506a9b02d0d36ad5c09adb0fe))
* **readme:** describe base plugins ([53b1a95](https://github.com/oleg-putseiko/gesture-control/commit/53b1a952aea2c5a959efc97f8099505d7c7395cb))
* **readme:** describe package scripts ([3fc8780](https://github.com/oleg-putseiko/gesture-control/commit/3fc878064d27d0510d63ebb4951e340371a35ac1))
* **readme:** describe plugin api ([2eea458](https://github.com/oleg-putseiko/gesture-control/commit/2eea458dfee501b4fbd6a155efbe8d93e1c52188))
* **readme:** describe plugin execute function parameters ([0300193](https://github.com/oleg-putseiko/gesture-control/commit/0300193d60084d2fe501a6a2c40891ea46d8a5df))
* **readme:** describe repository structure ([71dccfe](https://github.com/oleg-putseiko/gesture-control/commit/71dccfe03b6ec67333c5414df5da0abef49580e2))


### 🚀 Features

* **detector:** add detector class ([6fdb7cf](https://github.com/oleg-putseiko/gesture-control/commit/6fdb7cf313ea5bb6a4e301a6526649a52161e04f))
* **package:** add a start application script ([b57a462](https://github.com/oleg-putseiko/gesture-control/commit/b57a4625e98faa70688243606147edf5dee8a6bc))
* **package:** add setup and cleanup repository scripts ([3917123](https://github.com/oleg-putseiko/gesture-control/commit/3917123fc8d7de4b70bae391b305b7f9f77daa56))
* **package:** validate the python version when setting up the package ([8101a50](https://github.com/oleg-putseiko/gesture-control/commit/8101a5062bc9c37c73e2b14d1f0b6ba022094ff6))
* **plugin:** add plugin template ([cc96930](https://github.com/oleg-putseiko/gesture-control/commit/cc96930e2ce5c250f8429b8041297dc13d3ef080))
* **plugins:** add ascii box base plugin ([6db26a6](https://github.com/oleg-putseiko/gesture-control/commit/6db26a6fcc14202acea6dc80517c9db02060262a))
* **plugins:** add base gesture plugins ([3c05f0a](https://github.com/oleg-putseiko/gesture-control/commit/3c05f0a39ad0b946aca640aba63d1ea9bf771572))
* **plugins:** add name and description fiels into a plugin manifest ([cd6aec5](https://github.com/oleg-putseiko/gesture-control/commit/cd6aec518406e2b32fa5a070b9819f9e669e0acf))
* **plugins:** add the ability to execute the swipe-up plugin with the left hand ([fd64cec](https://github.com/oleg-putseiko/gesture-control/commit/fd64cec2a0f7769a65438ec2d4153c2acdcccb30))
* **plugins:** replace the system swipe left/right plugins with the arrow left/right plugins ([1e27a56](https://github.com/oleg-putseiko/gesture-control/commit/1e27a5681c2741a1f36b90b997b65ec182f37e86))
* **plugins:** update the new plugin template ([4c60e56](https://github.com/oleg-putseiko/gesture-control/commit/4c60e56a7d670feac754754fa585e8c10c1ef863))
* **renderer:** add renderer class ([dbabe0b](https://github.com/oleg-putseiko/gesture-control/commit/dbabe0b40cfdcfdda4fb4593aa42fe35688d2348))
* **tracker:** add tracker class ([03aaf25](https://github.com/oleg-putseiko/gesture-control/commit/03aaf25d2be8785366d8636f663c4f7066614b47))


### 📦 Build System & Deps

* **deps:** bump pillow version to 12.2.0 ([132c094](https://github.com/oleg-putseiko/gesture-control/commit/132c09488481309bde080949e72f94a111fd270d))
* **deps:** update pip requirement list ([1550591](https://github.com/oleg-putseiko/gesture-control/commit/15505913021ea596df9a83f32f203a470df006e0))
* **package:** add package metadata ([495c3ab](https://github.com/oleg-putseiko/gesture-control/commit/495c3abe7f8b048b135690105fe892eda660d32a))
* **package:** bump package version to 1.0.0-canary.1 ([e4cc5f6](https://github.com/oleg-putseiko/gesture-control/commit/e4cc5f6db13ba29d4007a290a09b58f8e042fa96))
* **package:** bump package version to 1.0.0-canary.2 ([b34611d](https://github.com/oleg-putseiko/gesture-control/commit/b34611db6696ec76c5fd38473af0c04049b74c5d))
* **package:** set package version to 1.0.0-canary.0 ([c971365](https://github.com/oleg-putseiko/gesture-control/commit/c9713657f81615cf662511610c55f6668a05448b))
* **python:** bump python version to 3.12.13 ([306cd96](https://github.com/oleg-putseiko/gesture-control/commit/306cd9672b3b65246be87541af8300322d88b5c2))


### ⚙️ CI/CD

* **changelog:** add changelog generation ([3bd9133](https://github.com/oleg-putseiko/gesture-control/commit/3bd91335de1acdfc439ebc751178643435081c83))
* **dependabot:** configure github dependabot ([56872dc](https://github.com/oleg-putseiko/gesture-control/commit/56872dc0806d9c3971293d6fd89edec94010416f))
