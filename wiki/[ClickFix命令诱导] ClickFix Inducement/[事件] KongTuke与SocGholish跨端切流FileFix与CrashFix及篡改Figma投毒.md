# [事件] KongTuke与SocGholish跨端切流FileFix与CrashFix及篡改Figma投毒

* **攻击类型**：ClickFix / FileFix / CrashFix 跨端命令诱导与 FakeUpdates 流量分发（恶意扩展、合法 Electron 宿主投毒与跨平台窃密/后门）
* **活跃时间与地区**：2018 年起（`TA569`/`SocGholish`）、2022-09 起（`TA2726`）、2024-12 至 2026-11 跨端持续演进（2026-06-18 执法行动 Operation Endgame 联合荷兰 NHCTU、加拿大 RCMP、美国 FBI、德国 BKA 及 Europol 打击 `TA569`，但关联链条至 2026-11 仍活跃）· 全球范围（北美：美国/加拿大；大洋洲：澳大利亚；欧洲：英国/法国/荷兰/意大利；覆盖医疗、教育、律所、地产、零售、中小企业和日活数百万访客的高流量站点）· 定量指标：Operation Endgame 查封全球逾 100 台服务器与域名并协助清理修复 **14,971 个被入侵网站**；恶意扩展 `NexShield` 仅在开源 `background.js` 增量植入 **3,276 字节**（约 +14%），即以单轮 10 亿次（`1e9`）端口循环触发浏览器崩溃；篡改版 `Figma Desktop` 包内含 76 个文件（植入 207 MB `keystorage.js` 与 7.6 MB Rust 后门），在 2026-10-26 感染某中小企业主机后**无杀软告警潜伏运行约 30 天**。
* **涉事软件与样本**：
  * **核心威胁团伙与 TDS**：`KongTuke`（亦追踪为 `LandUpdate808` / `TAG-124`）、`SocGholish`（`TA569` / `GhoLoader` / `ParrotTDS`）、`TA2726`（滥用 `Keitaro TDS` 与伪造 WordPress 插件反向代理）、`TA2727`；下游关联勒索家族 `Wastedlocker`、`LockBit`、`RansomHub`。
  * **仿冒品牌、宿主与恶意扩展**：Notepad++（`notepad-plus-plus.bonuscos[.]com`、`notefusion.sitemites[.]com`）、Microsoft Teams（`microsoft.team-chaats[.]com`）、FileZilla（`filezila-project[.]com`）、UltraViewer（`ultra-viewer[.]com`）、CutePDF（`cute-pdf[.]com`）、Advanced IP Scanner（`advanceipscaner[.]com`）、Google Chrome / Safari / Edge 浏览器更新、合法签名 `Rene.E Facebook Widget`（侧载 `DOILoader`）、`uBlock Origin Lite` 仿冒扩展 `NexShield`（Chrome 商店 ID `cpcdkmjddocikjdkbbeiaafnpdbdafmi`，开发者注册邮箱 `alaynna6899@gmail.com`）、正版签名 `Figma Desktop 124.7.4`（`Figma.exe`，`%APPDATA%\figmaUpdater\`，隐藏计划任务 `\figmaUpdate`）、`Exodus 24.33.4`（`exodusUpdater`）。
  * **多端载荷与本地实样家族**：Windows 端 `Interlock RAT`、`ModeloRAT`（WinPython `WPy64-31401` + `modes.py`）、`GhoLoader`（`Google Launcher.js`）、`Lumma Stealer`、`DeerStealer`、篡改 `Figma` 内的 Rust Tor 后门（内嵌 `Arti 0.42`/`0.34`、`dga.rs`、`_stealer.dll`、`IElevator`、`formgrabber.dll` 及被滥用的正版签名 `WinpkFilter` 驱动 `ndisrd.sys`）、以及本地实样 `KongTuke-BPLSideload-Batch`（`TRegSvr.exe` + `vclimg370.bpl`）；macOS 端 `FrigidStealer`（Go + WailsIO 临时签名 DMG/Mach-O）；Android 端 `Marcher` 银行木马 APK。
  * **关键基础设施与 C2**：Malwarebytes 观测域 `topsportracing[.]com`、`chessive[.]com`、`212.34.130[.]110`、`peter-secrets-diana-yukon[.]trycloudflare[.]com`；TA2726/TA2727/TA569 域 `blackshelter[.]org`、`rednosehorse[.]com`、`deski[.]fastcloudcdn[.]com`、`cloudfasterapp[.]com`、`askforupdate[.]org`（FrigidStealer C2）、`platform[.]exathomeswebuyarizona[.]com`、`js-new[.]newtoyourgame[.]com`；Huntress 观测域 `nexsnield[.]com`、`199.217.98[.]108`、`fyvw2oiv[.]top`、`170.168.103[.]208`、`158.247.252[.]178`（ModeloRAT C2）；ADAMnetworks 观测域 `firebase.emeraldpineventuresllc[.]com`（`207.246.103.187` / `45.63.58.83`）、Tor v3 洋葱域 `x6uecilpnpaeg4omu4tpukgq4ksgneic5z7mwhwuqkmodhtccdovalid[.]onion:80`、DGA 域 `matrixutsys904[.]top` / `apexlunarsztech[.]top` / `novacdgridiisys[.]top` -> `95.133.230.83`；本地实样域 `webguard5639[.]com`（同日关联 `appkey5484[.]com`）。
  * **核心哈希（SHA-256）**：`Google Launcher.js` `db0fb61794a8b6964b3ce493209c664b85081057da3ff3147ad9da98b12cdb79`；2026-07 `Figma app.asar` `32733ce0e78292616b101e7a4f76fc5e3a0363e37a73acab181b68d79c44ccba`、`keystorage.js` `a8354be1991e6e991c621f0083979ef66716e7ebe0819fe7b108ba6a3cb0ffed`、Rust Tor 后门 `8ac6b4936defa7a0844df1f56325fe4d8fd2ebe36a297f8a84fc3e855135ade5`、`_stealer.dll` `d60c4cafda83556d4c72d36305472a9b5714d5dc3547f7060d4b9b36123525e4`、`formgrabber.dll` `b0fe2e18a183b65ffaeda3fa52562f2db0437497e0f871c98911705ece2f2938`、`ndisrd.sys` `c8fe333069fe87faae7623008bbd0c4d17492d577f17fc7f9ff6c4c2767ef491`、正版 `Figma.exe` `90d03e1cc1c469aa26e1e200f1a9b9ce330c01e9892d4d2a2d976a91dc814a2c`；`ModeloRAT`（`modes.py`）`c15f44d6abb3a2a882ffdc9b90f7bb5d1a233c0aa183eb765aa8bfba5832c8c6`；`NexShield` CRX `c46af9ae6ab0e7567573dbc950a8ffbe30ea848fac90cd15860045fe7640199c`、`background.js` `fbfce492d1aa458c0ccc8ce4611f0e2d00913c8d51b5016ce60a7f59db67de67`、GateKeeper DLL `6399c686eba09584bbbb02f31d398ace333a2b57529059849ef97ce7c27752f4`；`FrigidStealer`（Safari/Chrome 版）`e1202c017c76e06bfa201ad6eb824409c2529e887bdaf128fc364bdbc9e1e214` / `274efb6bb2f95deb7c7f8192919bf690d69c3f3a441c81fe2a24284d5f274973`；`Marcher` APK `ca172f8d36326fc0b6adef9ea98784fd216c319754c5fc47aa91fce336c7d79a`；`DOILoader` `fbccc8952710a8a50655f4fe3a880c8373411b7ec40e54aabd7eaff3f1d0137b` / `d34c95c0563c8a944a03ee1448f0084dfb94661c24e51c131541922ebd1a2c75`；`Interlock RAT` 配置 `28a9982cf2b4fc53a1545b6ed0d0c1788ca9369a847750f5652ffa0ca7f7b7d3`；关联本地实样 `KongTuke-BPLSideload-Batch` `6bb845dfe223a23c4c891c0031fc1fb63812ba2bf560148a3a81e288710df389`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索广告劫持、被黑站反向代理与跨地域 TDS 切流

* **行为序列与强迫交互**：
  1. **恶意广告与品牌克隆（Malwarebytes / Huntress）**：受害者在谷歌搜索 `notepad` 或广告拦截器时，点击置顶赞助广告进入仿冒下载站（如 `notefusion.sitemites[.]com` → `notepad-plus-plus.bonuscos[.]com`），或被引导至 Chrome 应用商店安装高仿 `uBlock Origin Lite` 的恶意扩展 `NexShield`（2026-01）。后者借 Chrome Alarms API 延迟 60 分钟才激活恶性逻辑（此后每 10 分钟触发），切断用户对安装时间与故障的因果联想。
  2. **跨国与跨端 TDS 分流（Proofpoint 2025/2026）**：`TA2726` 通过被入侵网站上的伪造 WordPress 插件实施反向代理（访客流量不直接暴露 `TA2726` 域名），随后按地区与终端 OS 动态切流：北美流量多导流至 `TA569`（`SocGholish` / `ParrotTDS`），英法及其他国家流量导流至 `TA2727` 分发 Windows MSI、macOS DMG 或 Android APK。即便 2026-06 Operation Endgame 清理逾 1.49 万个站点，`SocGholish` 上游投放链至 2026-11 依然活跃。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段对话，搜索广告及商店页以正常工具描述招揽点击。

![阶段 1 实景（报告原图）：谷歌搜索 `notepad` 时置顶出现的 `notefusion.sitemites.com` 恶意赞助广告结果](../assets/report_screenshots/p4_cf/www-malwarebytes-com-8843ea70a7_96c2ecef.png)

#### 阶段 2：触发假更新、离线显示报错或人为制造浏览器崩溃（CrashFix）

* **行为序列与强迫交互**：
  1. **多品牌假验证与离线渲染报错（Malwarebytes）**：在仿冒 Notepad++、Teams、FileZilla 等下载站点击下载后，跳转至高仿 Cloudflare 页面，以“浏览器不支持正确离线显示此文档”或安全检查为由逼迫交互。
  2. **人机交互校验与跨端假更新（Proofpoint）**：`SocGholish` 脚本检测访客非爬虫、未开启开发者工具、非 WordPress 管理员且**鼠标移动满 10 次**后，才将整页替换为浏览器更新弹窗；`TA2727` 对 macOS Safari/Chrome 用户投递带对应浏览器图标的 DMG（诱导右键选择「打开」以绕过 Gatekeeper 并借 `osascript` 仿系统偏好设置框索取管理员密码），对 Android 用户推送 `Marcher` APK。
  3. **蓄意耗尽资源引爆崩溃（Huntress CrashFix）**：`NexShield` 扩展在满足 C2 连通与弹窗关闭条件后，调用 `makeBatch()` 无限循环单轮创建 10 亿次（`1e9`）`chrome.runtime` 端口连接耗尽 CPU 与内存，并在本地存储写入时间戳。受害者被迫强制结束并重启浏览器后，扩展随即弹出 400×600 尺寸的 `/whats-new` 虚假安全警报，谎称浏览器「异常停止」且关闭即在 10 分钟后再次崩溃，形成反复强迫循环。
* **真实诱骗原话 / 界面文案**：

> **【Malwarebytes 披露仿冒 Cloudflare 与文档离线故障原话】**
> * `"verify you are human by completing the action below"`（“请完成以下操作以验证您是真人”）
> * `"Your browser does not support correct offline display of this document. Please follow the instructions below using the \"Fix it\" button"`（“您的浏览器不支持正确离线显示此文档。请使用 ‘Fix it’ 按钮按照以下说明操作”）
>
> **【Huntress 披露 NexShield CrashFix 崩溃重启警告原话】**
> * `"stopped abnormally"` / `"Security issues detected"`（浏览器重启弹窗声称浏览器“异常停止运行”，点击扫描后报“检测到安全问题”）
>
> **【原文转述话术】**
> * Proofpoint 披露的跨端 FakeUpdates 话术：向 Windows、macOS（Safari/Chrome）及 Android 访客提示其浏览器版本存在安全风险或必须立即更新（`"Update"`），引导下载对应平台的伪造更新包或按步骤右键打开绕过系统拦截。

![阶段 2 实景（报告原图）：仿冒 Notepad++ x64 官方下载站界面 `notepad-plus-plus.bonuscos.com` 诱导点击下载](../assets/report_screenshots/p4_cf/www-malwarebytes-com-8843ea70a7_69b8a367.png)

#### 阶段 3：ClickFix / CrashFix 运行框与 FileFix 资源管理器地址栏强迫交互

* **行为序列与强迫交互**：
  1. **ClickFix / CrashFix 快捷键执行**：在假验证或 CrashFix 警告窗点击「Fix It」或「Run Scan」后，页面静默将恶意命令写入剪贴板（同时展示诸如 `"edge.exe -fix-browser -hash=..."` 的无害伪装指令并禁用 `F12`/右键复制以防审查），指引受害者按 `Win + R`、`Ctrl + V` 与 `Enter` 执行；早期变体直接调用隐藏 PowerShell，2025-12 起 `KongTuke` 改用将系统 `finger.exe` 重命名复制后连接远端服务器并将响应管道送入命令行解释器。
  2. **FileFix 地址栏免运行框绕过（DFIR Report 线索）**：针对已对 `Win + R` 产生警觉的企业办公人员，`KongTuke` 演进出 `FileFix` 变体，通过网页隐藏文件上传控件直接唤起系统文件资源管理器，诱导用户按 `Ctrl + L` 聚焦地址栏并粘贴执行剪贴板中的路径命令，进一步投放 `Interlock RAT`。
  3. **跨端 `blob:` 无痕下载与本地实样代理穿透**：在 `SocGholish` 链中，点击下载按钮通过 `postMessage` 通知由 `data:` URI 加载的隐藏 iframe，在客户端借助 `URL.createObjectURL()` 通过 `blob:` 链接落地 `Google Launcher.js`（仅 410 字节）；而在关联本地实样 `6bb845df` 中，批处理脚本启用 `curl` 域凭据代理协商及证书吊销跳过参数穿透政企网关拉取组件。
* **真实诱骗原话 / 界面文案**：

> **【Malwarebytes 披露仿 Cloudflare 窗口引导原话】**
> * `"Press the key combination [Win] + R and then CTRL + V, then press Enter."` / `"Fix It"` / `"Retry"`（“请按组合键 Win + R，然后按 CTRL + V，接着按 Enter。” / “修复” / “重试”）
> * `"notepad-plus-plus.org needs to review the security of your connection before proceeding."`（“notepad-plus-plus.org 需要在继续前审查您的连接安全性。”）

![阶段 3 实景（报告原图）：跳转至 `additional-check.html` 弹出 `Fix It` 按钮与 `Win+R / CTRL+V / Enter` 指引并向剪贴板写入下载命令](../assets/report_screenshots/p4_cf/www-malwarebytes-com-8843ea70a7_d0459551.png)

#### 阶段 4：加域靶向远控（ModeloRAT）与正版签名 Figma 宿主长期潜伏盗窃

* **行为序列与强迫交互**：
  1. **加域环境 VIP 定向投递（Huntress `ModeloRAT`）**：`KongTuke` 脚本扫描 50 余种分析工具与虚拟机特征，并校验主机是否加入企业 Active Directory 域（区分 `WORKGROUP` 与域控标记）。个人工作站走多层算术混淆 + 每周 DGA + 硬件评分筛选，而**加域企业终端**直接投递便携 `WinPython`（`WPy64-31401`）在内存中启动 `ModeloRAT`（`modes.py`），借 `MonitoringService` 及仿冒 `Spotify47` / `Adobe2841` 的注册表启动项驻留，支持执行任意命令与下发 EXE/DLL/Python 模块。
  2. **篡改版 Figma Desktop 托管 Rust Tor 后门（ADAMnetworks，2026-10 至 11）**：`Google Launcher.js` 执行 70 秒后在 `%APPDATA%\figmaUpdater\` 释放正版签名 `Figma Desktop 124.7.4`（76 个文件）及每 3 分钟触发的隐藏计划任务 `\figmaUpdate`。因官方未开启 Electron ASAR 完整性校验，被篡改的 `app.asar` 首行加载 207 MB `keystorage.js`，直接在 `Figma.exe` 合法签名进程内映射运行 7.6 MB Rust 后门，通过内置 `Arti 0.42` Tor 客户端连接公共 v3 洋葱服务并备有 3 日周期 DGA 域名（种子 `hgusub73hc`）。该后门在受害中小企业主机**无杀软告警潜伏约 30 天**，期间接收指令加载 Chromium 窃密插件 `_stealer.dll`（搭配 `IElevator` 绕过应用绑定加密盗取密码与 Cookie）及表单拦截插件 `formgrabber.dll`（安装正版签名 `WinpkFilter` 驱动 `ndisrd.sys` 将浏览器流量导流至本地 `7176` 端口进行 HTTPS 中间人捕获）。
  3. **多端窃密与侧载收割**：`TA2727` Windows 链借助签名程序 `Rene.E Facebook Widget` 侧载 `DOILoader` 运行加密在 `.m4a` 中的 `Lumma` / `DeerStealer`；macOS `FrigidStealer` 搜集浏览器 Cookie、桌面/文档敏感情报及 Apple Notes 外传至 `askforupdate[.]org`；本地实样 `6bb845df` 注册用户态自定义 URL 协议经 `explorer.exe` 触发 Delphi `TRegSvr.exe` 侧载 `vclimg370.bpl`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨集群共享交付链与正版 Electron ASAR 完整性盲区**：
  * 对比 2026-01 `KongTuke ClickFix` 与 2026-10 `SocGholish` 投递的 `figmaUpdater` 安装包可见，76 个文件中 75 个字节级完全一致，且均硬编码同一 Tor 洋葱地址与 DGA 种子，共享 `C:\Users\root\` 编译 PDB 路径（亦见于 2026-07 意大利假发票及 2026-09 Exodus 样本），印证不同前端初始访问代理（ClickFix vs FakeUpdates）正稳定向同一后端运营方供货。由于 `Figma.exe` 编译期未开启 Electron `EnableEmbeddedAsarIntegrityValidation` 与 `OnlyLoadAppFromAsar` 熔断开关，攻击者可在不破坏可执行文件合法数字签名的前提下篡改 `app.asar` 并借 `koffi` FFI 原语在宿主进程内零派生子进程执行解密载荷。
* **多层次反分析、企业代理穿透与罕见组件侧载**：
  * `KongTuke` 在终端阶段结合 `finger.exe` 重命名管道、AMSI 内存修补与 Unicode 规范化绕过、AES-256-CBC + XOR 双重解密、以及基于硬件特征累加的数值指纹评分屏蔽虚拟机；本地实样 `6bb845df` 虽伪装 `.ps1` 后缀实为批处理脚本，探测 `%APPDATA%\Microsoft\Windows\Themes` 可写性后调用 `curl` 启用域代理协商与证书跳过参数穿透企业出口代理，改以冷门 Delphi `TRegSvr.exe` 配合 `.bpl` 包及自定义协议劫持规避常见 DLL 侧载审计。
* **防御缓解要点**：建议从「边界网络协议检测、浏览器扩展与宿主治理、终端离地与异常安装监控」三类父类控制收敛风险：阻断直接出站至未知 Tor 节点/桥梁及短周期随机 `.top` 域连接，重点检测非浏览器进程（如 `Figma.exe`）建立 Tor 回路或开启本地 `7176` 监听与 `ndisrd` 驱动加载；严格审计浏览器扩展安装来源与 `Win+R`/资源管理器地址栏粘贴执行；禁止非签名脚本或用户态 `%APPDATA%` 目录下运行 `WinPython`、`finger.exe`、`TRegSvr.exe` 等异常工具并监测伪造知名软件名的计划任务与 Run 键值。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malwarebytes: 'Fix It' social-engineering scheme impersonates several brands (2024-12)](https://www.malwarebytes.com/blog/threat-intel/2024/12/fix-it-social-engineering-scheme-impersonates-several-brands)
  * [Proofpoint: An Update on Fake Updates — Two New Actors, FrigidStealer Mac Malware & Marcher APK (2025)](https://www.proofpoint.com/us/blog/threat-insight/update-fake-updates-two-new-actors-and-new-mac-malware)
  * [The DFIR Report: KongTuke FileFix Leads to New Interlock RAT Variant (2025-07-14)](https://thedfirreport.com/2025/07/14/kongtuke-filefix-leads-to-new-interlock-rat-variant)
  * [Huntress: Dissecting CrashFix — KongTuke's Malicious Browser Extension NexShield (2026)](https://www.huntress.com/blog/malicious-browser-extention-crashfix-kongtuke)
  * [Proofpoint: Operation Endgame Disrupts SocGholish Operation (2026)](https://www.proofpoint.com/us/blog/threat-insight/sayonara-socgholish-operation-endgame-disrupts-major-cybercrime-operation)
  * [ADAMnetworks: SocGholish drops a trojanized Figma app (2026)](https://adamnet.works/blog/socgholish-trojanized-figma-rust-tor-backdoor)
* **真实下载样本**：
  * MalwareBazaar（`KongTuke-BPLSideload-Batch`，SHA-256：`6bb845dfe223a23c4c891c0031fc1fb63812ba2bf560148a3a81e288710df389`）：[bazaar.abuse.ch/sample/6bb845dfe223a23c4c891c0031fc1fb63812ba2bf560148a3a81e288710df389/](https://bazaar.abuse.ch/sample/6bb845dfe223a23c4c891c0031fc1fb63812ba2bf560148a3a81e288710df389/) | 本地总库：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/KongTuke-BPLSideload-Batch_6bb845dfe223_6bb845dfe223a23c4c891c0031fc1fb63812ba2bf560148a3a81e288710df389.zip`、`payloads/KongTuke-BPLSideload-Batch_6bb845dfe223a23c.ps1` | 解析档案：`wiki/[ClickFix命令诱导] ClickFix Inducement/[sample] Windows_202609_KongTuke_ClickFix_CorpProxyNegotiateCurl_DelphiTRegSvrBPLSideload_6bb845df.md`
