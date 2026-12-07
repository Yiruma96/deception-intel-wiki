# [事件] KongTuke 与 SocGholish 流量分发跨端切流（FileFix / NexShield CrashFix / 篡改 Figma 与 Marcher APK）

* **攻击类型**：ClickFix命令诱导
* **活跃时间与地区**：2024–2026 · 全球企业与个人跨平台终端（Windows / macOS / Android）
* **涉事软件与样本**：`KongTuke`（`LandUpdate808`，`Interlock RAT` 配置 `28a9982cf2b4fc53a1545b6ed0d0c1788ca9369a847750f5652ffa0ca7f7b7d3`、恶意扩展 `NexShield` 投递 `ModeloRAT` `c15f44d6abb3a2a882ffdc9b90f7bb5d1a233c0aa183eb765aa8bfba5832c8c6`）与 `SocGholish`（`TA569` / `TA2726` / `TA2727`，`Google Launcher.js` `db0fb61794a8b6964b3ce493209c664b85081057da3ff3147ad9da98b12cdb79`、macOS `FrigidStealer` `e1202c017c76e06bfa201ad6eb824409c2529e887bdaf128fc364bdbc9e1e214`、Android `Marcher` `ca172f8d36326fc0b6adef9ea98784fd216c319754c5fc47aa91fce336c7d79a`）

### 攻击链路还原（行为序列 × 真实话术）

| 阶段 | 行为序列与强迫交互模式 | 真实诱骗原话 / 话术类型 |
| :--- | :--- | :--- |
| **1. 接触/引流** | `SocGholish` 借助 Keitaro TDS 在被黑正版网站等待真实访客鼠标移动满 10 次后放行；`KongTuke` 则通过伪文档离线预览报错页或仿冒广告拦截扩展 `NexShield` 切入。 | **【伪装文档离线渲染报错】**<br>「Your browser does not support correct offline display of this document...」 |
| **2. 诱导进入/下载** | `SocGholish` 按终端类型精准三路分流：Windows 下发 `blob:` 脚本与篡改 `app.asar` 的合法签名 `Figma.exe`，macOS 下发伪浏览器更新 `FrigidStealer` DMG，Android 下发 `Marcher` APK；`KongTuke` 的 `NexShield` 扩展则在潜伏后故意耗尽内存制造浏览器崩溃假象。 | **【故意引爆崩溃后的异常终止警告】**<br>浏览器重启后强弹扩展安全警告，声称浏览器「stopped abnormally」（异常停止运行）需执行本地扫描修复。 |
| **3. 端内强迫交互** | 为绕过企业员工对 `Win+R` 的警惕，`KongTuke` 借网页隐藏文件上传框直接唤起 Windows 文件资源管理器，诱导用户按 `Ctrl + L` 聚焦地址栏并粘贴执行剪贴板中的路径命令（`FileFix`）。 | — |
| **4. 盗刷/收割** | 对企业域内办公机定向投递 `Interlock RAT`、`ModeloRAT` 或隐藏在 `Figma.exe` 内的后门，实施内网渗透与凭据窃取。 | — |

### 汇聚信源与样本
* [Malwarebytes: 'Fix It' social-engineering scheme impersonates several brands (2024-12)](https://www.malwarebytes.com/blog/threat-intel/2024/12/fix-it-social-engineering-scheme-impersonates-several-brands)
* [Proofpoint: An Update on Fake Updates — Two New Actors, FrigidStealer Mac Malware & Marcher APK (2025)](https://www.proofpoint.com/us/blog/threat-insight/update-fake-updates-two-new-actors-and-new-mac-malware)
* [The DFIR Report: KongTuke FileFix Leads to New Interlock RAT Variant (2025-07-14)](https://thedfirreport.com/2025/07/14/kongtuke-filefix-leads-to-new-interlock-rat-variant/)
* [Huntress: Dissecting CrashFix — KongTuke's Malicious Browser Extension NexShield (2026)](https://www.huntress.com/blog/malicious-browser-extention-crashfix-kongtuke)
* [Proofpoint: Operation Endgame Disrupts SocGholish Operation (2026)](https://www.proofpoint.com/us/blog/threat-insight/sayonara-socgholish-operation-endgame-disrupts-major-cybercrime-operation)
* [ADAMnetworks: SocGholish drops a trojanized Figma app (2026)](https://adamnet.works/blog/socgholish-trojanized-figma-rust-tor-backdoor/)

### 实测在野样本逆向剖析（直接挂载）
- [[samples/[sample] Windows_202609_KongTuke_ClickFix_CorpProxyNegotiateCurl_DelphiTRegSvrBPLSideload_6bb845df|Windows 2026-09 KongTuke（首次入库 FileFix/ClickFix 顶流集群）企业代理穿透载荷（curl --proxy-negotiate 下载 Borland TRegSvr.exe + vclimg370.bpl 实施 Delphi BPL 侧载实样）]]（`2026-09-23` | `Windows` | `6bb845dfe223`）
