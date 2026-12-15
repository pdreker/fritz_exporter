## [2.6.2](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v2.6.1...fritzexporter-v2.6.2) (2026-04-19)


### Bug Fixes

* acknowledge CI and test improvements from [#573](https://github.com/pdreker/fritz_exporter/issues/573), [#574](https://github.com/pdreker/fritz_exporter/issues/574), [#575](https://github.com/pdreker/fritz_exporter/issues/575) ([ff6bdae](https://github.com/pdreker/fritz_exporter/commit/ff6bdae4fe3e3d07db8887c3c2794e1084f5ac07))
* add changelog entries for bug fixes in [#573](https://github.com/pdreker/fritz_exporter/issues/573) ([04801a5](https://github.com/pdreker/fritz_exporter/commit/04801a55f6d914a314b62a9501c372434ea985c5))
* fritz_connection_mode metric was missing the serial label ([#573](https://github.com/pdreker/fritz_exporter/issues/573)) ([3a7c5e5](https://github.com/pdreker/fritz_exporter/commit/3a7c5e5d2c7085f6b6f151e69d857e8e8170c3df))
* fritz_connection_mode metric was missing the serial label and access_type could be None ([#573](https://github.com/pdreker/fritz_exporter/issues/573)) ([35c53a8](https://github.com/pdreker/fritz_exporter/commit/35c53a8e9ed3c970db2c5f9a68ef30e97864a85a))
* HomeAutomation capability used incorrect 'battery' key instead of 'battery_level' ([#573](https://github.com/pdreker/fritz_exporter/issues/573)) ([423f7d1](https://github.com/pdreker/fritz_exporter/commit/423f7d170a1a67fd442dd743e3d6a7d5da378f33))
* HomeAutomation capability was checking wrong key 'battery' instead of 'battery_level' ([#573](https://github.com/pdreker/fritz_exporter/issues/573)) ([504e687](https://github.com/pdreker/fritz_exporter/commit/504e6875b49d38001321a40300209ae0c5a21e77))


### Documentation

* add AGENTS.md with project conventions and architecture guide ([#576](https://github.com/pdreker/fritz_exporter/issues/576)) ([53f3742](https://github.com/pdreker/fritz_exporter/commit/53f37424c42039d62b9e72dd3a3e10e9b82f1036))

## [4.1.0](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v4.0.3...fritzexporter-v4.1.0) (2026-12-15)


### Features

* **docsis:** export modulation order as a gauge ([#829](https://github.com/pdreker/fritz_exporter/issues/829)) ([2ed4e49](https://github.com/pdreker/fritz_exporter/commit/2ed4e497237e8a4d8e0ed2644285d0905454c10e)), closes [#825](https://github.com/pdreker/fritz_exporter/issues/825)


### Documentation

* AGENTS.md says tests are linted, as pyproject.toml does ([#818](https://github.com/pdreker/fritz_exporter/issues/818)) ([371fa33](https://github.com/pdreker/fritz_exporter/commit/371fa336f7142250eda0ca71f380ac3689b5102c))

## [4.0.3](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v4.0.2...fritzexporter-v4.0.3) (2026-11-05)


### Bug Fixes

* **helm:** image follows the chart appVersion again ([#803](https://github.com/pdreker/fritz_exporter/issues/803)) ([aa1fd28](https://github.com/pdreker/fritz_exporter/commit/aa1fd281659cdee41ecedfede94d3c46b18926e2))

## [4.0.2](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v4.0.1...fritzexporter-v4.0.2) (2026-11-05)


### Documentation

* build with MkDocs and publish to GitHub Pages as well ([#799](https://github.com/pdreker/fritz_exporter/issues/799)) ([50ee4e4](https://github.com/pdreker/fritz_exporter/commit/50ee4e445993cef39faca51a1e68f00aef98e948))
* link to the docs on GitHub Pages ([#802](https://github.com/pdreker/fritz_exporter/issues/802)) ([423cac6](https://github.com/pdreker/fritz_exporter/commit/423cac69bf9a0667afb5d45104ae8764d33b662f))

## [4.0.1](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v4.0.0...fritzexporter-v4.0.1) (2026-10-31)


### Bug Fixes

* exit cleanly on SIGTERM ([#790](https://github.com/pdreker/fritz_exporter/issues/790)) ([00b2b3e](https://github.com/pdreker/fritz_exporter/commit/00b2b3e1079e08024736c64bead03eb2ac0add64))
* **grafana:** Home power as stacked bands with a total line ([#781](https://github.com/pdreker/fritz_exporter/issues/781)) ([51cde2f](https://github.com/pdreker/fritz_exporter/commit/51cde2fb924c09320b047d3fed665c1a8fd43f06))


### Documentation

* point to fritz_logextractor for the event log ([#789](https://github.com/pdreker/fritz_exporter/issues/789)) ([99721fd](https://github.com/pdreker/fritz_exporter/commit/99721fd8b4ff196f9100a659efcae07f5f44cf37))

## [4.0.0](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v3.5.1...fritzexporter-v4.0.0) (2026-10-24)


### ⚠ BREAKING CHANGES

* fritz_device_reachable no longer has a serial label.
* the labels above are gone from the data series; join the new _info metrics to get them (see the upgrade notes).
* the image runs as user 65534; mounted config and password files must be readable by it. --donate-data, --upload-data and --sanitize are gone.
* **config:** unknown config keys, a device without password or password_file, and duplicate device names stop the exporter at startup. A device without name is now named after its hostname, which changes the friendly_name label of its series; set name (FRITZ_NAME) to keep it.
* ip_address is no longer a label of fritz_wan_connection_uptime_seconds_total and fritz_wan_connection_status; ip_address, hostname, interface, port and model are no longer labels of fritz_host_active and fritz_host_speed. Join fritz_wan_connection_info / fritz_host_info instead.
* **webui:** devices on Fritz!OS before 7.24 that use web UI metrics (smart home, DOCSIS, REST API) now stop the exporter unless allow_unsafe_md5_password is set.

### Features

* **config:** refuse unknown keys, missing passwords and duplicate names; name defaults to the hostname ([#750](https://github.com/pdreker/fritz_exporter/issues/750)) ([e4a108e](https://github.com/pdreker/fritz_exporter/commit/e4a108e118dcf5601b4aca773f52e3b254ea6717))
* **fiber:** read optical levels from the web UI when TR-064 reports zero ([#730](https://github.com/pdreker/fritz_exporter/issues/730)) ([d917f4b](https://github.com/pdreker/fritz_exporter/commit/d917f4b7392144aee4a4b575b4bfa6e2bc224816))
* **grafana:** generated Overview and Home dashboards replace the three old ones ([#755](https://github.com/pdreker/fritz_exporter/issues/755)) ([b770ac4](https://github.com/pdreker/fritz_exporter/commit/b770ac4b792183e7bee1e6a5fc6bec0c95d3b591))
* image runs as nobody from uv.lock, listens on 0.0.0.0 in containers; remove --donate-data ([#751](https://github.com/pdreker/fritz_exporter/issues/751)) ([b5a6473](https://github.com/pdreker/fritz_exporter/commit/b5a6473286fe9e7cd793e75f59dc73a5cac2a9a0))
* move addresses and host names to fritz_wan_connection_info and fritz_host_info ([#749](https://github.com/pdreker/fritz_exporter/issues/749)) ([9abbc76](https://github.com/pdreker/fritz_exporter/commit/9abbc76b2c9cf0e2211d6ba976489739cd21103d))
* move the remaining changing labels to _info metrics ([#758](https://github.com/pdreker/fritz_exporter/issues/758)) ([e36466f](https://github.com/pdreker/fritz_exporter/commit/e36466fea054b21099dab438b193477a5a89dc2d))


### Bug Fixes

* 64-bit WAN byte totals; hide DSL line quality while DSL is off ([#764](https://github.com/pdreker/fritz_exporter/issues/764)) ([433a696](https://github.com/pdreker/fritz_exporter/commit/433a69649f5ed618ec65fdbb67ee5f9220fd6381))
* bound the login challenge parameters ([046fb6e](https://github.com/pdreker/fritz_exporter/commit/046fb6e4c1197ca75f8a4dd3d82bdf9bbabb9040))
* contain setup errors and unreadable replies, fix thermostat off/on, duplicates and web logins ([#757](https://github.com/pdreker/fritz_exporter/issues/757)) ([73fa882](https://github.com/pdreker/fritz_exporter/commit/73fa88237a39f6b2227d877db6394481db89df1a))
* **device:** only an unanswered request makes a device unreachable; set up devices in one place ([#747](https://github.com/pdreker/fritz_exporter/issues/747)) ([16af5c0](https://github.com/pdreker/fritz_exporter/commit/16af5c0c1033a8561b41bf78ed78b6014f2365e6))
* fritz_device_reachable keyed by name; stat panels show values now ([#770](https://github.com/pdreker/fritz_exporter/issues/770)) ([6ec6232](https://github.com/pdreker/fritz_exporter/commit/6ec6232ed0e9f13d5203202cc4abde427e9fb59b))
* **grafana:** cable line rate, USP colours, unknown interfaces; test gaps ([#760](https://github.com/pdreker/fritz_exporter/issues/760)) ([424a95b](https://github.com/pdreker/fritz_exporter/commit/424a95b7c0e199577c5a4218c7556650e610c1d5))
* **grafana:** correct switch mode and problem level labels, current values for changing labels ([#756](https://github.com/pdreker/fritz_exporter/issues/756)) ([97a98ed](https://github.com/pdreker/fritz_exporter/commit/97a98eddf3666be69a7a111b399b6ff35218cda3))
* **grafana:** error panels show events per minute as lines ([#772](https://github.com/pdreker/fritz_exporter/issues/772)) ([068fc1d](https://github.com/pdreker/fritz_exporter/commit/068fc1d1cf914e3e050f1aee7885a02fbe91ac08))
* **grafana:** rate() panels work with a 60 s scrape interval ([#769](https://github.com/pdreker/fritz_exporter/issues/769)) ([fc31d20](https://github.com/pdreker/fritz_exporter/commit/fc31d20b9deb4ab6a9d5576cf3353550dfef7f8e))
* **grafana:** set the min step on rate() queries, not on the panel ([#771](https://github.com/pdreker/fritz_exporter/issues/771)) ([6dec6df](https://github.com/pdreker/fritz_exporter/commit/6dec6df7c0263343bb755a810456f09b2b5c6377))
* keep the session id and user name out of web UI error messages ([#721](https://github.com/pdreker/fritz_exporter/issues/721)) ([e199a13](https://github.com/pdreker/fritz_exporter/commit/e199a13613438ea1248e2622a0db63c7d34dd8a2))
* last review findings ([#763](https://github.com/pdreker/fritz_exporter/issues/763)) ([91987bc](https://github.com/pdreker/fritz_exporter/commit/91987bc4c7bacc9192f036d939a3c1d0fbe65ca9))
* **mesh:** skip mesh metrics on bad topology data instead of failing the scrape ([#737](https://github.com/pdreker/fritz_exporter/issues/737)) ([469a64b](https://github.com/pdreker/fritz_exporter/commit/469a64b24a02f614dac88f454b9828660c8ac0ad))
* name the device the same way in every log message ([#743](https://github.com/pdreker/fritz_exporter/issues/743)) ([a65eda7](https://github.com/pdreker/fritz_exporter/commit/a65eda7d5fa2704408f6cdcba917d851b394e26b))
* read device data through typed accessors and contain bad replies ([#740](https://github.com/pdreker/fritz_exporter/issues/740)) ([f8a553f](https://github.com/pdreker/fritz_exporter/commit/f8a553f9e7b24735d6b7aa1264018cc32ca6df45))
* report the installed version instead of "develop" ([#739](https://github.com/pdreker/fritz_exporter/issues/739)) ([5a277d1](https://github.com/pdreker/fritz_exporter/commit/5a277d1c2425ffd9449e811e2d8a2f5f50b72e0e))
* retry offline devices in the background, no scrape at registration, Helm ports ([#759](https://github.com/pdreker/fritz_exporter/issues/759)) ([45b2b0a](https://github.com/pdreker/fritz_exporter/commit/45b2b0a6be1414998d0e1bb0bb9057b997e0b9f2))
* **types:** annotate context managers as Generator ([#753](https://github.com/pdreker/fritz_exporter/issues/753)) ([05c0fcd](https://github.com/pdreker/fritz_exporter/commit/05c0fcda343d8c3ac370e81d47380a52c760885f))
* **webui:** ask for the PBKDF2 login challenge ([#741](https://github.com/pdreker/fritz_exporter/issues/741)) ([e1e8b6f](https://github.com/pdreker/fritz_exporter/commit/e1e8b6fdbe9d7caaa90d57edae5e80cbd3ea8c5f))
* **webui:** one request path, re-login only on a rejected session, MD5 refusal per device ([#746](https://github.com/pdreker/fritz_exporter/issues/746)) ([b3a1725](https://github.com/pdreker/fritz_exporter/commit/b3a172538da12f148a2d99e95e89f719df0dde51))
* **webui:** refuse the legacy MD5 web login unless allowed ([765402b](https://github.com/pdreker/fritz_exporter/commit/765402bc188096ca38575dd3c5962b096b0c7df0))
* **webui:** send the PBKDF2 response AVM expects and back off after a refused login ([#742](https://github.com/pdreker/fritz_exporter/issues/742)) ([5b1e48f](https://github.com/pdreker/fritz_exporter/commit/5b1e48fd967e706ca7be172b0f0dd044e8564368))
* **webui:** tighten and clarify login challenge checks ([fdb78c7](https://github.com/pdreker/fritz_exporter/commit/fdb78c75ccc836f0b0b37e9f6dc06f91e7674d17))


### Documentation

* advise a separate exporter user with a long random password ([18173be](https://github.com/pdreker/fritz_exporter/commit/18173bea7fa0e314447fd2113489bbd7018a0ca3))
* describe allow_unsafe_md5_password and the MD5 login ([e28f332](https://github.com/pdreker/fritz_exporter/commit/e28f332112ef6f9fe967d84486908d7378c28356))
* examples use image tag 4 ([#754](https://github.com/pdreker/fritz_exporter/issues/754)) ([ec83d36](https://github.com/pdreker/fritz_exporter/commit/ec83d36c4beaf6a143f5ec0d9fda00e554e10111))
* fix stale and misleading passages from the exit review ([#761](https://github.com/pdreker/fritz_exporter/issues/761)) ([4ed4cc3](https://github.com/pdreker/fritz_exporter/commit/4ed4cc3ae4b04f4bf29af6e54785f015f84a93e4))
* naming rules for new metrics; existing names stay ([#745](https://github.com/pdreker/fritz_exporter/issues/745)) ([2aa7456](https://github.com/pdreker/fritz_exporter/commit/2aa74567eccb3ea0b971d56a3b26f8b0240009e8))

## [3.5.1](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v3.5.0...fritzexporter-v3.5.1) (2026-10-02)


### Bug Fixes

* log unsupported TR-064 actions at INFO instead of WARNING ([e615d1d](https://github.com/pdreker/fritz_exporter/commit/e615d1deb0a678fb1221b75f2003f706a3ebdd97)), closes [#701](https://github.com/pdreker/fritz_exporter/issues/701)

## [3.5.0](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v3.4.0...fritzexporter-v3.5.0) (2026-09-30)


### Features

* add delegated IPv6 prefix info metric ([61706fb](https://github.com/pdreker/fritz_exporter/commit/61706fb02e93ceb238ae79e48d305798f1c33a55))
* add DOCSIS cable channel metrics, auto-detected on cable boxes ([8d009df](https://github.com/pdreker/fritz_exporter/commit/8d009df15bb28cccfd1353c3ad5e6203774ff533))
* add per-connection IPv4/IPv6 status, uptime, IP address and media type metrics via the Fritz!OS REST API ([8d009df](https://github.com/pdreker/fritz_exporter/commit/8d009df15bb28cccfd1353c3ad5e6203774ff533))
* add telephony number count metric ([#705](https://github.com/pdreker/fritz_exporter/issues/705)) ([df023db](https://github.com/pdreker/fritz_exporter/commit/df023db59858cadece95c0dcfabbd1526451daf9))
* add TR-069 management server metrics ([c8dade7](https://github.com/pdreker/fritz_exporter/commit/c8dade7ddd27c314414321aa80e517ec81c68b68))
* add USP controller enable metrics ([#708](https://github.com/pdreker/fritz_exporter/issues/708)) ([b716353](https://github.com/pdreker/fritz_exporter/commit/b7163533021fd0c506bb6c5c27ef5b5a7a88bdfe))
* add WAN segment utilization metrics via the Fritz!OS web interface ([8d009df](https://github.com/pdreker/fritz_exporter/commit/8d009df15bb28cccfd1353c3ad5e6203774ff533))
* report cable connections as fritz_connection_mode 5 ([8d009df](https://github.com/pdreker/fritz_exporter/commit/8d009df15bb28cccfd1353c3ad5e6203774ff533))


### Bug Fixes

* apply the connection timeout to every web UI request ([8d009df](https://github.com/pdreker/fritz_exporter/commit/8d009df15bb28cccfd1353c3ad5e6203774ff533))
* **grafana:** use byte counters for transfer volume ([5e752f5](https://github.com/pdreker/fritz_exporter/commit/5e752f5ac75c75917ef79caec4ee0224882f5518))
* keep scanning hosts when one leaves the host table mid-scan (UPnP error 714) ([8d009df](https://github.com/pdreker/fritz_exporter/commit/8d009df15bb28cccfd1353c3ad5e6203774ff533))
* parse web UI XML with defusedxml ([8d009df](https://github.com/pdreker/fritz_exporter/commit/8d009df15bb28cccfd1353c3ad5e6203774ff533))
* **tls:** separate local TLS from remote access for TR-064 and web UI ([c3684f5](https://github.com/pdreker/fritz_exporter/commit/c3684f50a84687d1414077c813c2353fd3f62752)), closes [#700](https://github.com/pdreker/fritz_exporter/issues/700)
* **webui:** keep TR-064 port separate from UI ([4eba617](https://github.com/pdreker/fritz_exporter/commit/4eba617eb50c0859b5317abf24fc89670c831544))
* **webui:** skip certificate verification for self-signed Fritz!Box cert ([375933d](https://github.com/pdreker/fritz_exporter/commit/375933d896330f94f1873a3f2ec00a967f3c22ad)), closes [#700](https://github.com/pdreker/fritz_exporter/issues/700)


### Documentation

* add contributing guide ([75fa095](https://github.com/pdreker/fritz_exporter/commit/75fa09534aaaf97f93d4e7de4ca7b662cb26a46d))
* bring port, TLS and config docs up to date ([8d009df](https://github.com/pdreker/fritz_exporter/commit/8d009df15bb28cccfd1353c3ad5e6203774ff533))
* **grafana:** correct MER panel description ([053e95f](https://github.com/pdreker/fritz_exporter/commit/053e95fa20328839f366015ea058fc6be74c1a80))
* note DOCSIS 3.1 error counters and list FRITZ!Box 6660 as tested ([3bae33f](https://github.com/pdreker/fritz_exporter/commit/3bae33fc3dd17a1438c7b81124b5d9df792a6823))

## [3.4.0](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v3.3.2...fritzexporter-v3.4.0) (2026-09-22)


### Features

* add exporter self-monitoring scrape counters ([c7a57dd](https://github.com/pdreker/fritz_exporter/commit/c7a57dddf390ded9e4f653a0466c4d0160260184))


### Bug Fixes

* **deps:** configure Dependabot for uv ([#679](https://github.com/pdreker/fritz_exporter/issues/679)) ([73c7ae8](https://github.com/pdreker/fritz_exporter/commit/73c7ae8008409800cc243ee9145652a583455aeb))
* **lint:** exclude agent instructions from Ruff ([b71565a](https://github.com/pdreker/fritz_exporter/commit/b71565a328edff89582b2a832886f955201664b7))
* prevent parallel scrapes from deadlocking behind a stuck device ([#677](https://github.com/pdreker/fritz_exporter/issues/677)) ([813c774](https://github.com/pdreker/fritz_exporter/commit/813c77460d829807a5428ed5086efb5654a0effc))
* treat requests transport errors as an unreachable device ([af25c89](https://github.com/pdreker/fritz_exporter/commit/af25c890a549c7aecdfce26cf65a7eb027823787))

## [3.3.2](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v3.3.1...fritzexporter-v3.3.2) (2026-07-25)


### Bug Fixes

* clean up remaining ruff format and lint failures ([#662](https://github.com/pdreker/fritz_exporter/issues/662)) ([bf9468f](https://github.com/pdreker/fritz_exporter/commit/bf9468f7a013ace26e022cfa3deb152e1c95562d))
* patch FritzConnection at its actual construction site in WanFiber tests ([#661](https://github.com/pdreker/fritz_exporter/issues/661)) ([79c7362](https://github.com/pdreker/fritz_exporter/commit/79c736285eeef308cf94ccdcb6e97f5a16af0259)), closes [#658](https://github.com/pdreker/fritz_exporter/issues/658)
* reject explicitly-empty env config values instead of silently defaulting ([#664](https://github.com/pdreker/fritz_exporter/issues/664)) ([b9fa363](https://github.com/pdreker/fritz_exporter/commit/b9fa36372f22d654cbee3ae929c5fc900ac06a25)), closes [#654](https://github.com/pdreker/fritz_exporter/issues/654)
* skip empty-string Layer1 64-bit max bitrate on unsupported WAN types ([#668](https://github.com/pdreker/fritz_exporter/issues/668)) ([b0f99cd](https://github.com/pdreker/fritz_exporter/commit/b0f99cd07f3219de441e60ef9c1345ae9aa7b766))
* stop swallowing lint/test failures in CI, add ty gate ([#663](https://github.com/pdreker/fritz_exporter/issues/663)) ([e2d1611](https://github.com/pdreker/fritz_exporter/commit/e2d16117e13492e74e3cb16290d95cee11e049a4)), closes [#657](https://github.com/pdreker/fritz_exporter/issues/657)


### Performance Improvements

* collect home-automation metrics via a single AHA HTTP call ([#667](https://github.com/pdreker/fritz_exporter/issues/667)) ([daf19de](https://github.com/pdreker/fritz_exporter/commit/daf19dea430ec5b7817e2d0e5ad3cba073b880a5))

## [3.3.1](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v3.3.0...fritzexporter-v3.3.1) (2026-07-24)


### Bug Fixes

* audit and reduce noqa suppressions ([#659](https://github.com/pdreker/fritz_exporter/issues/659)) ([e1d2750](https://github.com/pdreker/fritz_exporter/commit/e1d2750ebebb81e772ad0da825ea130b8f7270a4))

## [3.3.0](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v3.2.2...fritzexporter-v3.3.0) (2026-07-24)


### Features

* add fibre/GPON metrics and multi-gig Layer1 rates ([#650](https://github.com/pdreker/fritz_exporter/issues/650)) ([21c1c7f](https://github.com/pdreker/fritz_exporter/commit/21c1c7fc73d96f2a567a94ff9079078eefd10566))
* support AVM WAN remote TR-064 ([#652](https://github.com/pdreker/fritz_exporter/issues/652)) ([2b3a22a](https://github.com/pdreker/fritz_exporter/commit/2b3a22ace02db6328288b53d910e4e77e925e228))

## [3.2.2](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v3.2.1...fritzexporter-v3.2.2) (2026-07-14)


### Bug Fixes

* **capabilities:** disambiguate concurrent same-type mesh backhaul links ([#646](https://github.com/pdreker/fritz_exporter/issues/646)) ([2422d9b](https://github.com/pdreker/fritz_exporter/commit/2422d9bb043c78777c7cae9f9a05abb4c2c2eddd))

## [3.2.1](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v3.2.0...fritzexporter-v3.2.1) (2026-07-09)


### Bug Fixes

* **capabilities:** keep device reachable when host table shrinks mid-scan ([#641](https://github.com/pdreker/fritz_exporter/issues/641)) ([2b68e2e](https://github.com/pdreker/fritz_exporter/commit/2b68e2e4e50f555d829df62b97058f1d8bf0c8a2))

## [3.2.0](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v3.1.2...fritzexporter-v3.2.0) (2026-06-16)


### Features

* **capabilities:** add mesh backhaul link metrics (MeshTopology) ([#634](https://github.com/pdreker/fritz_exporter/issues/634)) ([68bec7e](https://github.com/pdreker/fritz_exporter/commit/68bec7e9eb14a0b74001757e58dc7cdff458bdf6))
* **capabilities:** add opt-in per-client WiFi metrics (signal + speed) ([#633](https://github.com/pdreker/fritz_exporter/issues/633)) ([b0ea678](https://github.com/pdreker/fritz_exporter/commit/b0ea6786973cf664d91e886d5b62d1780c7c6865))


### Bug Fixes

* **collector:** keep WAN-less devices available so mesh repeaters export metrics ([#632](https://github.com/pdreker/fritz_exporter/issues/632)) ([ebca860](https://github.com/pdreker/fritz_exporter/commit/ebca860cd2864eeff7fd5a26174d6f3c90b13050))
* **helm:** fix namespace in ServiceMonitor ([#628](https://github.com/pdreker/fritz_exporter/issues/628)) ([6f6accb](https://github.com/pdreker/fritz_exporter/commit/6f6accb047e97cdaf36ffa76ce753c96d87ff92d))


### Documentation

* sync AGENTS.md with wifi_client_info config and data_donation module ([#637](https://github.com/pdreker/fritz_exporter/issues/637)) ([314973e](https://github.com/pdreker/fritz_exporter/commit/314973edbd17b1a6a593c39a9b57938666964679))

## [3.1.2](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v3.1.1...fritzexporter-v3.1.2) (2026-06-08)


### Bug Fixes

* **release:** correct uv.lock jsonpath for release-please ([#624](https://github.com/pdreker/fritz_exporter/issues/624)) ([fb92e67](https://github.com/pdreker/fritz_exporter/commit/fb92e67521e2943b5366c8b99737555230613ed4))

## [3.1.1](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v3.1.0...fritzexporter-v3.1.1) (2026-06-08)


### Bug Fixes

* harden security review follow-ups ([#622](https://github.com/pdreker/fritz_exporter/issues/622)) ([66f6b7a](https://github.com/pdreker/fritz_exporter/commit/66f6b7a6d95796a3292a09a66862ecd91b07f174))

## [3.1.0](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v3.0.0...fritzexporter-v3.1.0) (2026-06-07)


### Features

* add per-device connection_timeout option ([#619](https://github.com/pdreker/fritz_exporter/issues/619)) ([332ab5a](https://github.com/pdreker/fritz_exporter/commit/332ab5a131c94ec32e69ca9b31fc34726fa0f431))


### Documentation

* document dual config paths and attrs validation patterns in AGENTS.md ([#620](https://github.com/pdreker/fritz_exporter/issues/620)) ([8feb9c7](https://github.com/pdreker/fritz_exporter/commit/8feb9c73ff98a94090d20e5e2df1b0ea12ce28b8))
* update AGENTS.md to reflect current tooling and Python version ([#616](https://github.com/pdreker/fritz_exporter/issues/616)) ([f5b7d77](https://github.com/pdreker/fritz_exporter/commit/f5b7d772d8ce185b3b3f71d4b8e9c1ccda16a5bc))

## [3.0.0](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v2.6.2...fritzexporter-v3.0.0) (2026-06-04)


### ⚠ BREAKING CHANGES

* default listen_address is now 127.0.0.1 instead of 0.0.0.0. Deployments that rely on the old default to expose the exporter on all interfaces will need to set listen_address or FRITZ_LISTEN_ADDRESS explicitly. See docs/upgrading.rst for details.
* fritz_ha_* Prometheus metrics now include a populated device_id label. The label was previously always emitted as an empty string due to the bug; it now carries the real device ID value. Prometheus treats changed label sets as new time series, so existing HA metric series will be replaced by new ones on the first scrape after upgrading, causing counter resets. Any dashboards or alerts filtering on device_id="" will stop matching. See docs/upgrading.rst for migration notes.

### Features

* change default listen_address from 0.0.0.0 to 127.0.0.1 ([#610](https://github.com/pdreker/fritz_exporter/issues/610)) ([61a5193](https://github.com/pdreker/fritz_exporter/commit/61a5193fa7d0b03942f866270f664028b4fbffba))
* recover devices that were online at registration but went offline during collection ([#580](https://github.com/pdreker/fritz_exporter/issues/580)) ([9289ec6](https://github.com/pdreker/fritz_exporter/commit/9289ec66eccc215e4f91aef1051b048f25f5ee79))


### Bug Fixes

* code review phase 1 — logging, data_donation, HostInfo, asyncio ([#608](https://github.com/pdreker/fritz_exporter/issues/608)) ([e0ac742](https://github.com/pdreker/fritz_exporter/commit/e0ac742cb2cb3778b39d4219a8404ff247ac857b))
* handle FritzLookUpError in HostInfo capability probe ([#612](https://github.com/pdreker/fritz_exporter/issues/612)) ([33d9387](https://github.com/pdreker/fritz_exporter/commit/33d93872b54ca96861ba0ccc825e0989373abb75))
* resolve SonarCloud issues — naming clash, complexity, literal duplication ([#613](https://github.com/pdreker/fritz_exporter/issues/613)) ([c812aa7](https://github.com/pdreker/fritz_exporter/commit/c812aa7b44d5b847e53750dcd61c533379f37db1))
* resolve type errors surfaced by ty migration ([#606](https://github.com/pdreker/fritz_exporter/issues/606)) ([0a0a834](https://github.com/pdreker/fritz_exporter/commit/0a0a834d6acd420da8ed74f554a0d71342087350))


### Documentation

* add CLAUDE.md and update AGENTS.md with branching rules and uv migration ([#607](https://github.com/pdreker/fritz_exporter/issues/607)) ([ea75cb2](https://github.com/pdreker/fritz_exporter/commit/ea75cb2a8fc128715ad8fe520270284785cc7f3c))
* add Grafana dashboards JSON to source code ([#586](https://github.com/pdreker/fritz_exporter/issues/586)) ([0d318f7](https://github.com/pdreker/fritz_exporter/commit/0d318f768b23047a17d5677dc24e2a06cb801140))
* add PR review checklist for docs, Dockerfile, and Helm chart to AGENTS.md ([#583](https://github.com/pdreker/fritz_exporter/issues/583)) ([13ea0c2](https://github.com/pdreker/fritz_exporter/commit/13ea0c284cbd3b8cd8c4d75116a225090e6e6b00))
* expand coding.rst with comprehensive developer documentation ([#584](https://github.com/pdreker/fritz_exporter/issues/584)) ([bfa0626](https://github.com/pdreker/fritz_exporter/commit/bfa0626b49fdca03e8b6d7c3062fcd10625dca2e))
* fix stale references, typos and update defaults ([#615](https://github.com/pdreker/fritz_exporter/issues/615)) ([512e912](https://github.com/pdreker/fritz_exporter/commit/512e912d53b9b994348365ef3e161dd6d13a6e6e))
* remove empty out-of-order 2.2.1 entry from CHANGELOG.md ([#581](https://github.com/pdreker/fritz_exporter/issues/581)) ([fb8706b](https://github.com/pdreker/fritz_exporter/commit/fb8706b25d7bd17e30e41c86baa1ded666c0bd5b))
* update home automation metrics description in index.rst ([#585](https://github.com/pdreker/fritz_exporter/issues/585)) ([44993d2](https://github.com/pdreker/fritz_exporter/commit/44993d2dbfe9b32a384c94803b1f51014352299c))


### Code Refactoring

* code review phase 2 — capability lifecycle, WlanConfigurationInfo, HomeAutomation ([#609](https://github.com/pdreker/fritz_exporter/issues/609)) ([b220fe7](https://github.com/pdreker/fritz_exporter/commit/b220fe75088b34c14bda8fc65068056822bddebc))

## [2.6.1](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v2.6.0...fritzexporter-v2.6.1) (2025-11-30)


### Bug Fixes

* enhance security warning for listen_address configuration and add deprecation warning ([#532](https://github.com/pdreker/fritz_exporter/issues/532)) ([29bccbc](https://github.com/pdreker/fritz_exporter/commit/29bccbccca19b0fe8a2470d0df8508647684a7b2))
* handle FritzAuthorizationError in FritzDevice connection ([#531](https://github.com/pdreker/fritz_exporter/issues/531)) ([8e16d1c](https://github.com/pdreker/fritz_exporter/commit/8e16d1c70e91017fda7ddd2f6391f53ed1a86cff))
* make FritzCollector.collect() safe against multiple parallel runs ([#529](https://github.com/pdreker/fritz_exporter/issues/529)) ([9395df2](https://github.com/pdreker/fritz_exporter/commit/9395df2ad2f612238db6960f2a591b208b9e7e59))

## [2.6.0](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v2.5.2...fritzexporter-v2.6.0) (2025-10-03)


### Features

* add fritz_connection_mode metric(fixes [#458](https://github.com/pdreker/fritz_exporter/issues/458)) ([#459](https://github.com/pdreker/fritz_exporter/issues/459)) ([f0899ce](https://github.com/pdreker/fritz_exporter/commit/f0899ce0441c86b45c6e5a3344d51f3ac41de563))

## [2.5.2](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v2.5.1...fritzexporter-v2.5.2) (2025-02-16)


### Bug Fixes

* **docs:** minimize Fritz!Box user permissions ([#436](https://github.com/pdreker/fritz_exporter/issues/436)) ([b137062](https://github.com/pdreker/fritz_exporter/commit/b13706253e6ee08120988ef7201b1f1b08132ff4))

## [2.5.1](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v2.5.0...fritzexporter-v2.5.1) (2024-11-11)


### Bug Fixes

* catch FritzConnectionException when checking capabilities ([191869d](https://github.com/pdreker/fritz_exporter/commit/191869d02080753206d29b57d5072caee2fcc2c4))

## [2.5.0](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v2.4.3...fritzexporter-v2.5.0) (2024-03-13)


### Features

* make listen address configurable (by @NyCodeGHG in [#315](https://github.com/pdreker/fritz_exporter/issues/315)) ([#316](https://github.com/pdreker/fritz_exporter/issues/316)) ([abc1671](https://github.com/pdreker/fritz_exporter/commit/abc1671dd74d6d4e480ec5747e12b08b1ffd0609))

## [2.4.3](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v2.4.2...fritzexporter-v2.4.3) (2024-03-10)


### Bug Fixes

* minor linting, make ARM builds work again ([#308](https://github.com/pdreker/fritz_exporter/issues/308)) ([1632029](https://github.com/pdreker/fritz_exporter/commit/16320292dc1ea5c1fba1f5d6dc4a5bb05467f579))

## [2.4.2](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v2.4.1...fritzexporter-v2.4.2) (2024-03-10)


### Documentation

* update copyright notice years ([0d19d27](https://github.com/pdreker/fritz_exporter/commit/0d19d27e4fc868d234c30c368f1aa8cb350866fd))
* Update Docker build instruction. ([65064f4](https://github.com/pdreker/fritz_exporter/commit/65064f47c446a88a1470f082393452b982af4234))

## [2.4.1](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v2.4.0...fritzexporter-v2.4.1) (2024-03-10)


### Bug Fixes

* ignore exceptions from parsing XML of AHA devices ([#303](https://github.com/pdreker/fritz_exporter/issues/303)) ([02197fa](https://github.com/pdreker/fritz_exporter/commit/02197fab4bb74eff8488ae03b84008535735c883))

## [2.4.0](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v2.3.1...fritzexporter-v2.4.0) (2024-03-09)


### Features

* add Homeautomation metrics via HTTP ([#273](https://github.com/pdreker/fritz_exporter/issues/273)) ([72f1361](https://github.com/pdreker/fritz_exporter/commit/72f136160943f4e9f3a9feec7c4d156af2b5e4cd))
* allow reading password from a file ([#296](https://github.com/pdreker/fritz_exporter/issues/296)) ([369f007](https://github.com/pdreker/fritz_exporter/commit/369f007f0543dffb6170bd16557a06c554d824bd))


### Bug Fixes

* Add more flexibility to helper script. ([#280](https://github.com/pdreker/fritz_exporter/issues/280)) ([86697fa](https://github.com/pdreker/fritz_exporter/commit/86697fa075c980530c9c45c6822cab9d44579a2e))
* **helm:** ServiceMonitor seems to like quotes now ([2e57ee9](https://github.com/pdreker/fritz_exporter/commit/2e57ee98d035cb27add47790852f29415d97b008))
* small correction for AHA HTTP metrics ([6658b8a](https://github.com/pdreker/fritz_exporter/commit/6658b8ad55374e00741a6dbc15ae709d99d43c30))

## [2.3.1](https://github.com/pdreker/fritz_exporter/compare/fritzexporter-v2.3.0...fritzexporter-v2.3.1) (2023-12-16)


### Bug Fixes

* add type hints to data_donation.py ([369748a](https://github.com/pdreker/fritz_exporter/commit/369748a2fb1672b01bf1d9b44845b0368d989c28))


### Documentation

* **homeauto:** explicitly mention missing metrics ([d827b5d](https://github.com/pdreker/fritz_exporter/commit/d827b5daa4d8f61fcbcf99c9df08ba6005992e77))

## [2.3.0](https://github.com/pdreker/fritz_exporter/compare/v2.2.4...v2.3.0) (2023-10-03)


### Features

* add home automation metrics ([5f35afb](https://github.com/pdreker/fritz_exporter/commit/5f35afb335ccc84333bb9219185e7409e051f47a))


### Bug Fixes

* add .readthedocs.yaml config file ([df7b150](https://github.com/pdreker/fritz_exporter/commit/df7b150f00f0542559a745fc02c4b40b4557c34a))
* make bail out message less verbose ([724fd01](https://github.com/pdreker/fritz_exporter/commit/724fd011a55485b7ddab3f69061fbdb2eb34326f))


### Documentation

* update copyright boilerplate ([baafe01](https://github.com/pdreker/fritz_exporter/commit/baafe01d6a8fffbe241db03b6fa813f4248ddb8d))

## [2.2.4](https://github.com/pdreker/fritz_exporter/compare/v2.2.3...v2.2.4) (2023-08-12)


### Bug Fixes

* returning the same metric samples multiple times ([020a7b7](https://github.com/pdreker/fritz_exporter/commit/020a7b78e893bd03778f67e43e37b94cc02aad92))
* When checking for capabilities fritzconnection may return FritzArgumentError which needs to be caught. ([87a47ee](https://github.com/pdreker/fritz_exporter/commit/87a47ee5fcf19e9cdb186f89c8230c443b07ccce))

## [2.2.3](https://github.com/pdreker/fritz_exporter/compare/v2.2.2...v2.2.3) (2023-04-01)


### Bug Fixes

* rmeove old actions and supersede release 2.2.2 ([1be640b](https://github.com/pdreker/fritz_exporter/commit/1be640b3a692a1402c1c4f85a3db6297b034fe01))

## [2.2.2](https://github.com/pdreker/fritz_exporter/compare/v2.2.1...v2.2.2) (2023-04-01)


### Bug Fixes

* **helm:** corrected secret to convert map to YAML string ([3814de2](https://github.com/pdreker/fritz_exporter/commit/3814de2b727670537f77a9cab36e786755a58ec5))
* **helm:** set interval to 60s ([d3f8854](https://github.com/pdreker/fritz_exporter/commit/d3f8854f5d423be8692ebf14b1413b11e647af20))
* **helm:** using selectorLabels var in ServiceMonitor ([6ecba54](https://github.com/pdreker/fritz_exporter/commit/6ecba54276e9cffbe1b20afc311d9240878adf55))
* remove need for _version.py ([434581b](https://github.com/pdreker/fritz_exporter/commit/434581ba027fd62d09b097af6c2f4fa813f294a5))
* sanitize (WANIPConnection1, GetInfo, NewExternalIPAddress) ([ebdf787](https://github.com/pdreker/fritz_exporter/commit/ebdf7874b0d3660b184e4d31342580c5114d564d))


### Documentation

* add link to dashboard also displaying host info metrics ([f6fd853](https://github.com/pdreker/fritz_exporter/commit/f6fd85381b4db79c436d5c8b0ff8f8e537ffea21))
* Add reference to PyPI in docs ([d53b03a](https://github.com/pdreker/fritz_exporter/commit/d53b03aa1fee864f3f8d539b90b933d7c2c5e5a8))
* fix badges in README ([685e5d2](https://github.com/pdreker/fritz_exporter/commit/685e5d20085c80d435fa232390593b7ec507d146))
* reduce warnings/caveats for "host_info" ([f614d5b](https://github.com/pdreker/fritz_exporter/commit/f614d5bd0db2ed8abd8f2782be079965e11a304e))

## [2.2.1-pre.6](https://github.com/pdreker/fritz_exporter/compare/v2.2.1-pre.5...v2.2.1-pre.6) (2022-12-29)



## [2.2.1-pre.5](https://github.com/pdreker/fritz_exporter/compare/v2.2.1-pre.4...v2.2.1-pre.5) (2022-12-29)



## [2.2.1-pre.4](https://github.com/pdreker/fritz_exporter/compare/v2.2.1-pre.3...v2.2.1-pre.4) (2022-12-29)



## [2.2.1-pre.3](https://github.com/pdreker/fritz_exporter/compare/v2.2.1-pre.2...v2.2.1-pre.3) (2022-12-29)


### Bug Fixes

* exporter does not honor log_level from config file. ([ad93945](https://github.com/pdreker/fritz_exporter/commit/ad93945eac60c780044946999d79735d0399d0f0)), closes [#116](https://github.com/pdreker/fritz_exporter/issues/116)
