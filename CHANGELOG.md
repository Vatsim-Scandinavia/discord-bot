# Changelog

## [2.10.0](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.9.0...v2.10.0) (2026-12-16)


### Features

* **station prefix:** show supervisors and administrators ([#247](https://github.com/Vatsim-Scandinavia/discord-bot/issues/247)) ([d64055c](https://github.com/Vatsim-Scandinavia/discord-bot/commit/d64055c6e8f2f55f631f6cb6aa457f5cb67df177))

## [2.9.0](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.8.0...v2.9.0) (2026-12-08)


### Features

* **userid:** lookup CID from discord userid ([#244](https://github.com/Vatsim-Scandinavia/discord-bot/issues/244)) ([637bb71](https://github.com/Vatsim-Scandinavia/discord-bot/commit/637bb7118730b2503762470d8010e7b3de4874ce))

## [2.8.0](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.7.1...v2.8.0) (2026-11-16)


### Features

* **roles:** Handling visiting controllers ([#242](https://github.com/Vatsim-Scandinavia/discord-bot/issues/242)) ([9b33e36](https://github.com/Vatsim-Scandinavia/discord-bot/commit/9b33e36c594aadc5e7f215f569a411f99975984a))

## [2.7.1](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.7.0...v2.7.1) (2026-10-30)


### Bug Fixes

* **faq:** update visiting/transfer links ([#240](https://github.com/Vatsim-Scandinavia/discord-bot/issues/240)) ([dc7b0d7](https://github.com/Vatsim-Scandinavia/discord-bot/commit/dc7b0d73b6fb847154ffd4264486207f3d55d79b))

## [2.7.0](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.6.2...v2.7.0) (2026-09-01)


### Features

* **faq:** answer a message with an FAQ from the context menu ([#230](https://github.com/Vatsim-Scandinavia/discord-bot/issues/230)) ([3d41dfc](https://github.com/Vatsim-Scandinavia/discord-bot/commit/3d41dfc66cb3a1c56c477b2e6747474b27530124))
* **faq:** collect a thumbs up or down on every FAQ answer ([#235](https://github.com/Vatsim-Scandinavia/discord-bot/issues/235)) ([a12edf0](https://github.com/Vatsim-Scandinavia/discord-bot/commit/a12edf01a0203079edf352f3ff2eb5f937eaa3ac))
* **faq:** move FAQ topics into Markdown files with stemming and weights ([#234](https://github.com/Vatsim-Scandinavia/discord-bot/issues/234)) ([da5f8f0](https://github.com/Vatsim-Scandinavia/discord-bot/commit/da5f8f0bb740f3c478926cbca8f2c9df69dd5959))


### Bug Fixes

* **faq:** turn down a topic the channel just heard ([#236](https://github.com/Vatsim-Scandinavia/discord-bot/issues/236)) ([ed670f0](https://github.com/Vatsim-Scandinavia/discord-bot/commit/ed670f045815fea13f95a9432dfc855a9b7f09a5))

## [2.6.2](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.6.1...v2.6.2) (2026-08-31)


### Bug Fixes

* **faq:** answer with the best matching topic, not the first defined ([#231](https://github.com/Vatsim-Scandinavia/discord-bot/issues/231)) ([63cd254](https://github.com/Vatsim-Scandinavia/discord-bot/commit/63cd2544330c3c7a6e9ee66d61dd3c9a7d042737))
* **faq:** let a resting topic silence itself, not the message ([#232](https://github.com/Vatsim-Scandinavia/discord-bot/issues/232)) ([a07e225](https://github.com/Vatsim-Scandinavia/discord-bot/commit/a07e2258c066316d4a310feba88801cb287b7bc6))


### Documentation

* rewrite and update the README till "completion" ([#228](https://github.com/Vatsim-Scandinavia/discord-bot/issues/228)) ([6a7632c](https://github.com/Vatsim-Scandinavia/discord-bot/commit/6a7632c2f3c398a7251ba762448853e9064bb470))

## [2.6.1](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.6.0...v2.6.1) (2026-08-30)


### Bug Fixes

* **roles:** add guard for accidentally missing CC data ([bfe00d9](https://github.com/Vatsim-Scandinavia/discord-bot/commit/bfe00d9fbde185ef32ff07adea7ef56cd62c76b3))
* **roles:** remove old rating roles & clean-up removed controllers ([#226](https://github.com/Vatsim-Scandinavia/discord-bot/issues/226)) ([3a494c7](https://github.com/Vatsim-Scandinavia/discord-bot/commit/3a494c7a2cdacffc2e96e600a0be57d6d9025377))


### Reverts

* introduce ad-hoc staffer that uses uhhh staffer ([f561c3e](https://github.com/Vatsim-Scandinavia/discord-bot/commit/f561c3e653606c04aebffe529670d81ac2bd3ded))

## [2.6.0](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.5.10...v2.6.0) (2026-08-10)


### Features

* **roles:** make CC to Discord role mappings configurable ([#221](https://github.com/Vatsim-Scandinavia/discord-bot/issues/221)) ([73fec93](https://github.com/Vatsim-Scandinavia/discord-bot/commit/73fec93c831c79ae5d7f0cacc4619d846feddcd5))

## [2.5.10](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.5.9...v2.5.10) (2026-07-19)


### Bug Fixes

* **api:** re-raise ClientError in post_data instead of swallowing it ([#219](https://github.com/Vatsim-Scandinavia/discord-bot/issues/219)) ([0a2cfaa](https://github.com/Vatsim-Scandinavia/discord-bot/commit/0a2cfaa1b55566d142258836c0fe7518a623029f))
* **bot:** catch unexpected on_ready failures with a broad handler ([#218](https://github.com/Vatsim-Scandinavia/discord-bot/issues/218)) ([282ff96](https://github.com/Vatsim-Scandinavia/discord-bot/commit/282ff96319291765bedf8fef0a347ec23804e3b1))

## [2.5.9](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.5.8...v2.5.9) (2026-07-19)


### Bug Fixes

* add signal number to shutdown logs ([bb5c7b7](https://github.com/Vatsim-Scandinavia/discord-bot/commit/bb5c7b7eb4cf17f38d1bf1f90499499bb55971ac))
* missing endorsement for visiting ([#213](https://github.com/Vatsim-Scandinavia/discord-bot/issues/213)) ([1f0c47e](https://github.com/Vatsim-Scandinavia/discord-bot/commit/1f0c47ef74e5cfcfb5dcd07ba93d030b605791dc))

## [2.5.8](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.5.7...v2.5.8) (2026-07-03)


### Bug Fixes

* **roles:** use lower-case matching for the role names ([96a51e4](https://github.com/Vatsim-Scandinavia/discord-bot/commit/96a51e4e87ed3e9fcf0c88f158be4a3a87c32535))

## [2.5.7](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.5.6...v2.5.7) (2026-05-19)


### Bug Fixes

* Discord errors while resetting nick should no longer leave the station nick stuck forever ([#210](https://github.com/Vatsim-Scandinavia/discord-bot/issues/210)) ([305e157](https://github.com/Vatsim-Scandinavia/discord-bot/commit/305e15744a9a8c42d0aa52487dd61e07ceb67700))

## [2.5.6](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.5.5...v2.5.6) (2026-05-15)


### Bug Fixes

* **messages:** correct grammar for channel reset ([#207](https://github.com/Vatsim-Scandinavia/discord-bot/issues/207)) ([46c0a03](https://github.com/Vatsim-Scandinavia/discord-bot/commit/46c0a03db2b68a3dbf83fcf7893d1118ac76ff4c))

## [2.5.5](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.5.4...v2.5.5) (2026-04-15)


### Bug Fixes

* error in getting logger through non-existent method ([#204](https://github.com/Vatsim-Scandinavia/discord-bot/issues/204)) ([c6d47a7](https://github.com/Vatsim-Scandinavia/discord-bot/commit/c6d47a7307de06bf6cb577cb4008f2aa99864289))

## [2.5.4](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.5.3...v2.5.4) (2026-04-15)


### Bug Fixes

* add missing ROLE_REASON ([#202](https://github.com/Vatsim-Scandinavia/discord-bot/issues/202)) ([17f1db3](https://github.com/Vatsim-Scandinavia/discord-bot/commit/17f1db3725cb3e579518ac8a11bf5753425de08f))


### Documentation

* update welcome link ([#201](https://github.com/Vatsim-Scandinavia/discord-bot/issues/201)) ([c27d9a4](https://github.com/Vatsim-Scandinavia/discord-bot/commit/c27d9a47f5bd2673a9586c59106bfb2ac519430e))

## [2.5.3](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.5.2...v2.5.3) (2026-04-13)


### Bug Fixes

* members without roles get excessive logging ([#198](https://github.com/Vatsim-Scandinavia/discord-bot/issues/198)) ([92841d5](https://github.com/Vatsim-Scandinavia/discord-bot/commit/92841d54e3e06f6ae97747dff84d8a4cdff33da3))

## [2.5.2](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.5.1...v2.5.2) (2026-04-02)


### Bug Fixes

* re-add missing python-multipart for fastapi ([d5ef839](https://github.com/Vatsim-Scandinavia/discord-bot/commit/d5ef8396eef8ef6c15dfe029e3142af68068ae07))

## [2.5.1](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.5.0...v2.5.1) (2026-04-02)


### Bug Fixes

* **station prefix:** extract CIDs to prevent nick flapping ([#195](https://github.com/Vatsim-Scandinavia/discord-bot/issues/195)) ([156a5ef](https://github.com/Vatsim-Scandinavia/discord-bot/commit/156a5ef98cf6d8778f0f5316d91c3968468416c7))
* **station prefix:** fixing incorrect strings ([#194](https://github.com/Vatsim-Scandinavia/discord-bot/issues/194)) ([692f8c1](https://github.com/Vatsim-Scandinavia/discord-bot/commit/692f8c1d8f140a339f8d865b51ff1b2d00775f1c))

## [2.5.0](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.4.9...v2.5.0) (2026-04-01)


### Features

* show pilot callsigns on nicknames ([#190](https://github.com/Vatsim-Scandinavia/discord-bot/issues/190)) ([c41a1f6](https://github.com/Vatsim-Scandinavia/discord-bot/commit/c41a1f6095e31d0066faad4f71a63b037b612c8b))


### Bug Fixes

* **station prefix:** add lock to member processing ([#191](https://github.com/Vatsim-Scandinavia/discord-bot/issues/191)) ([532fe6a](https://github.com/Vatsim-Scandinavia/discord-bot/commit/532fe6a484606f1cfaf8d27681d63279b7f00e6e))

## [2.4.9](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.4.8...v2.4.9) (2026-02-19)


### Bug Fixes

* extra argument added for function ([#186](https://github.com/Vatsim-Scandinavia/discord-bot/issues/186)) ([85a8471](https://github.com/Vatsim-Scandinavia/discord-bot/commit/85a8471506fd064f660deec5fdf2e4a2c308b08e))

## [2.4.8](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.4.7...v2.4.8) (2025-10-08)


### Bug Fixes

* update current VATSCA Discord rules ([f4caa99](https://github.com/Vatsim-Scandinavia/discord-bot/commit/f4caa998d0d68f891de5b664be45d3d6a0a2f335))

## [2.4.7](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.4.6...v2.4.7) (2025-08-17)


### Bug Fixes

* welcome that was swallowed somewhere ([#173](https://github.com/Vatsim-Scandinavia/discord-bot/issues/173)) ([c2fa64a](https://github.com/Vatsim-Scandinavia/discord-bot/commit/c2fa64ad868deb4fe4f013bde099332808067b2e))

## [2.4.6](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.4.5...v2.4.6) (2025-08-17)


### Bug Fixes

* faq tweaks ([#171](https://github.com/Vatsim-Scandinavia/discord-bot/issues/171)) ([485496b](https://github.com/Vatsim-Scandinavia/discord-bot/commit/485496b95db746395862c9c300fd88edebd3bb66))

## [2.4.5](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.4.4...v2.4.5) (2025-08-01)


### Bug Fixes

* support ICAO codes that end with I ([#168](https://github.com/Vatsim-Scandinavia/discord-bot/issues/168)) ([484ab7f](https://github.com/Vatsim-Scandinavia/discord-bot/commit/484ab7f792429993cfef9801c42dc36e61a5eb54))

## [2.4.4](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.4.3...v2.4.4) (2025-08-01)


### Bug Fixes

* bump required Python version to 3.13 or greater ([#163](https://github.com/Vatsim-Scandinavia/discord-bot/issues/163)) ([3ab9b30](https://github.com/Vatsim-Scandinavia/discord-bot/commit/3ab9b308d4efa2afcfbbe66f1f5fb0e4ea7827c1))
* Have AFIS possitions be reported as AFIS ([#167](https://github.com/Vatsim-Scandinavia/discord-bot/issues/167)) ([5da404f](https://github.com/Vatsim-Scandinavia/discord-bot/commit/5da404f30d327fbc84087e32842acc726652ade3))


### Documentation

* add myself ([#165](https://github.com/Vatsim-Scandinavia/discord-bot/issues/165)) ([c4f697e](https://github.com/Vatsim-Scandinavia/discord-bot/commit/c4f697e5273e20026cfcd3ec21c56e31553ed4b0))

## [2.4.3](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.4.2...v2.4.3) (2025-07-19)


### Bug Fixes

* **roles:** use laptop rather than tone-dependant technologist ([#160](https://github.com/Vatsim-Scandinavia/discord-bot/issues/160)) ([3795eba](https://github.com/Vatsim-Scandinavia/discord-bot/commit/3795ebac40bf534ad09a7af1fece9c9abdb309b9))

## [2.4.2](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.4.1...v2.4.2) (2025-07-19)


### Bug Fixes

* **roles:** use technologist emoji ([#158](https://github.com/Vatsim-Scandinavia/discord-bot/issues/158)) ([158f795](https://github.com/Vatsim-Scandinavia/discord-bot/commit/158f795eb75ccd27afbe1d407f1daf4e7c36a5f4))

## [2.4.1](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.4.0...v2.4.1) (2025-07-17)


### Bug Fixes

* added trained word ([#152](https://github.com/Vatsim-Scandinavia/discord-bot/issues/152)) ([60be42b](https://github.com/Vatsim-Scandinavia/discord-bot/commit/60be42b0a15d566c909e262999e9ce8bd913057d))
* correct reaction role order and better comments ([b33dd6f](https://github.com/Vatsim-Scandinavia/discord-bot/commit/b33dd6f2be7eb603fb0a2de8776ae7c4d52cc64c))
* **faq:** send embed together with message ([#149](https://github.com/Vatsim-Scandinavia/discord-bot/issues/149)) ([251a458](https://github.com/Vatsim-Scandinavia/discord-bot/commit/251a458e8d5df34930257fe2f6e15b2614ea279b))
* **roles:** add support for open tech role ([2a04a74](https://github.com/Vatsim-Scandinavia/discord-bot/commit/2a04a74e553bf8dc6c3f01abe8209024e043bdf6))


### Documentation

* **rules:** Proof Reading and Typos ([#155](https://github.com/Vatsim-Scandinavia/discord-bot/issues/155)) ([ddad6d0](https://github.com/Vatsim-Scandinavia/discord-bot/commit/ddad6d05e4f029c504452243b3d97f757b6880ca))

## [2.4.0](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.3.3...v2.4.0) (2025-06-08)


### Features

* FAQ messages ([#147](https://github.com/Vatsim-Scandinavia/discord-bot/issues/147)) ([87470a4](https://github.com/Vatsim-Scandinavia/discord-bot/commit/87470a45f4476ec171909eab20af5422895f1829))


### Bug Fixes

* add structured logging to sync_commands ([#145](https://github.com/Vatsim-Scandinavia/discord-bot/issues/145)) ([96b03fd](https://github.com/Vatsim-Scandinavia/discord-bot/commit/96b03fdd39486e0e026dd47152e099e33cdd4e73))
* **coordination:** allow workaround to fix users nicknames ([e330fd6](https://github.com/Vatsim-Scandinavia/discord-bot/commit/e330fd6a49ff2a57715cab7b7529d907eef204fa))
* **coordination:** divide nick restoration into two reasons ([#143](https://github.com/Vatsim-Scandinavia/discord-bot/issues/143)) ([d0d7de7](https://github.com/Vatsim-Scandinavia/discord-bot/commit/d0d7de7ef7ca5f869f853d1015eb93840e28b42c))
* **coordination:** only support separator rather than prefix and suffix ([#136](https://github.com/Vatsim-Scandinavia/discord-bot/issues/136)) ([8aef274](https://github.com/Vatsim-Scandinavia/discord-bot/commit/8aef274dd44c83ee32ccb28da01e0596f9bc3bb6))
* **coordination:** prevent and log users with invalid state ([#148](https://github.com/Vatsim-Scandinavia/discord-bot/issues/148)) ([3e53593](https://github.com/Vatsim-Scandinavia/discord-bot/commit/3e535939379f0f376860cd0364ac147cbe29a5dc))
* **coordination:** update cache together with command ([#141](https://github.com/Vatsim-Scandinavia/discord-bot/issues/141)) ([fc726be](https://github.com/Vatsim-Scandinavia/discord-bot/commit/fc726be6ab3dbbe12cb4e9e35d7d55fcb9e67203))
* **roles:** add additional reasons to understand flow ([52d24df](https://github.com/Vatsim-Scandinavia/discord-bot/commit/52d24df0ccee8f00b3ef0cb06aeffcec04bd0722))
* **roles:** integrate member update and check for modified nicks ([#140](https://github.com/Vatsim-Scandinavia/discord-bot/issues/140)) ([52d24df](https://github.com/Vatsim-Scandinavia/discord-bot/commit/52d24df0ccee8f00b3ef0cb06aeffcec04bd0722))

## [2.3.3](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.3.2...v2.3.3) (2025-04-22)


### Bug Fixes

* **coordination:** exception on duplicate prefix ([7f58a5c](https://github.com/Vatsim-Scandinavia/discord-bot/commit/7f58a5c0e0c61738b6070d50130314545d199439))
* **coordination:** remove underscores and CTR suffix ([917c604](https://github.com/Vatsim-Scandinavia/discord-bot/commit/917c604255ed2f5c44f5464b146948c6c99b1cc0))
* **coordination:** use _SUFFIX environment variable for callsign suffix ([#132](https://github.com/Vatsim-Scandinavia/discord-bot/issues/132)) ([760e3b2](https://github.com/Vatsim-Scandinavia/discord-bot/commit/760e3b22f20882d31accdef6e4e2b28966f4db65))

## [2.3.2](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.3.1...v2.3.2) (2025-04-15)


### Bug Fixes

* **coordination:** do not update controllers with unchanged name ([#127](https://github.com/Vatsim-Scandinavia/discord-bot/issues/127)) ([4bf34bd](https://github.com/Vatsim-Scandinavia/discord-bot/commit/4bf34bd9e5b2d934f9682c1d74bc63b2559d7173))

## [2.3.1](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.3.0...v2.3.1) (2025-04-14)


### Bug Fixes

* **coordination:** broken callsign updating due to typo ([#124](https://github.com/Vatsim-Scandinavia/discord-bot/issues/124)) ([e6e77e7](https://github.com/Vatsim-Scandinavia/discord-bot/commit/e6e77e70ed830b691ed8f133a63a5f160ee40626))

## [2.3.0](https://github.com/Vatsim-Scandinavia/discord-bot/compare/v2.2.0...v2.3.0) (2025-04-14)


### Features

* add callsign of online controllers to nicknames ([#121](https://github.com/Vatsim-Scandinavia/discord-bot/issues/121)) ([cc12018](https://github.com/Vatsim-Scandinavia/discord-bot/commit/cc120180a124656ec7d33d0695138501f5a6799a))
* allow regex for callsigns to get coordination prefix ([#121](https://github.com/Vatsim-Scandinavia/discord-bot/issues/121)) ([cc12018](https://github.com/Vatsim-Scandinavia/discord-bot/commit/cc120180a124656ec7d33d0695138501f5a6799a))
* shield callsign coordination feature behind CIDs ([#121](https://github.com/Vatsim-Scandinavia/discord-bot/issues/121)) ([cc12018](https://github.com/Vatsim-Scandinavia/discord-bot/commit/cc120180a124656ec7d33d0695138501f5a6799a))
