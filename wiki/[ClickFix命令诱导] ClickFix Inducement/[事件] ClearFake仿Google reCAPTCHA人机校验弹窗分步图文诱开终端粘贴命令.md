# [事件] ClearFake仿Google reCAPTCHA人机校验弹窗分步图文诱开终端粘贴命令

* **攻击类型**：ClickFix 命令诱导与区块链测试网 C2 分发（`EtherHiding`）· 仿 Google reCAPTCHA 跨平台图文诱导打开终端执行并并发投放双窃密远控
* **活跃时间与地区**：2025-05-26（入口合约 A 部署）→ 2025-06-18（执行追踪合约 D 部署）→ 2025-09-24 与 2025-09-30（Windows/macOS 合约 B/C 部署）→ 2026-05-26（TrendAI Research 结合瑞士企业 MDR 溯源披露）；关联在野单包实样捕获于 2024-11-07 及 2026-10/12 · 波及瑞士 WordPress 网站及全球 Windows 与 macOS 终端用户；报告记录单机落地 `38` 个嵌入式 Python 运行时文件及 `4.29 MB` 加密载荷，未披露整体感染数量与涉案金额
* **涉事软件与样本**：
  * **恶意家族与载荷组件**：`ClearFake`、`SectopRAT`（`.NET` 远控，含隐蔽次级桌面浏览器劫持）、`ACRStealer`（含 `helper.py`、`pythonw.exe` 及伪装于 VLC `.reloc` 节的 `4.29 MB` 加密体）、远程 WebDAV DLL `put34b.camp` 与 `_remote_debugging.pyd`、VLC 侧载三件套（`vlc.exe`、`libvlc.dll`、`libvlccore.dll`）；关联实样包含 `reCAPTCHA-ClickFix-AliOSS`（`1882cd2a`）、`FakeCaptcha-OneShotTask-PS1`（`96f7d97b`）、`FakeCaptcha-EverythingPersist-PS1`（`7623bd07`）、`FakeCaptcha-ClickFix-PS1`（`e0dba4d0`）
  * **仿冒品牌与滥用基础设施**：高仿 `Google reCAPTCHA`（内置真实 Google SVG 徽标或热链 `gstatic.com/recaptcha/api2/logo_48.png`）；滥用 Avast IP 地理定位接口（`ip-info.ff.avast[.]com/v2/info`）、Yandex Metrika（计数器 `99162160`，`mc.yandex[.]ru/metrika/tag.js`）、`download2324.mediafire[.]com`、`api.github[.]com`、`registry.npmjs[.]org`、`pypi[.]org`；实样端点涵盖阿里云新加坡 OSS `zip-store[.]oss-ap-southeast-1[.]aliyuncs[.]com/v2-sep-baba[.]txt`、`estyportl[.]com/g[.]php`（投递 `Outline.exe`）、`wall[.]casajuanchos[.]com/d/<BASE64_FP>`（投递 `Everything-1.5.0.1423b.x64.zip` / `Everything.exe`）及 `swapshome[.]com/verify[.]php`
  * **BNB Smart Chain 测试网合约体系**：共用部署钱包 `0xd71f4cdC84420d2bd07F50787B4F998b4c2d5290` 与公共测试网节点 `hxxps://bsc-testnet-rpc.publicnode[.]com/`；合约 A `0xA1decFB75C8C0CA28C10517ce56B710baf727d2e`（入口调度器）、合约 B `0x46790e2Ac7F3CA5a7D1bfCe312d11E91d23383Ff`（Windows ~43KB 覆盖层）、合约 C `0x68DcE15C1002a2689E19D33A3aE509DD1fEb11A5`（macOS 载荷，交易 `0x029adddb...`）、合约 D `0xf4a32588b50a59a82fbA148d436081A48d80832A`（链上执行追踪器，实现 `isGoalReached(uuid)` 与 `addtoList(string)`）；各合约实现 `set()`（`0x4ed3885e`）、`get()`（`0x6d4ce63c`）、`owner()`；本地跟踪 Cookie `cjs_id`（2 天 TTL）
  * **关联本地实样与 SHA-256**：`1882cd2a1c88983baf56c539f4957d36aae7f27d5339df7e97c03c807ce2cb79`（`j0mvnOAe.htm`，`3,991` B）；`96f7d97b54a2831d82bf6d0bed7bf8085dcfd22de94dc45a60a1a4dd52826b1e`（`stage2.ps1`，`2,734` B）；`7623bd07f235e9969183d6d4b5069b4689948e3996b04b4c5d39d90cbcbf0e52`（`pidor.ps1`，`898` B）；`e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963`（`k7zq2m.ps1`，`1,129` B）
  * **本地样本总库路径**：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/reCAPTCHA-ClickFix-AliOSS_1882cd2a1c88_1882cd2a1c88983baf56c539f4957d36aae7f27d5339df7e97c03c807ce2cb79.zip` 与 `payloads/reCAPTCHA-ClickFix-AliOSS_1882cd2a1c88983b.htm`；`Windows/malicious_samples/raw_archives/FakeCaptcha-OneShotTask-PS1_96f7d97b54a2_96f7d97b54a2831d82bf6d0bed7bf8085dcfd22de94dc45a60a1a4dd52826b1e.zip` 与 `payloads/FakeCaptcha-OneShotTask-PS1_96f7d97b54a2831d.ps1`；`Windows/malicious_samples/raw_archives/FakeCaptcha-EverythingPersist-PS_7623bd07f235_7623bd07f235e9969183d6d4b5069b4689948e3996b04b4c5d39d90cbcbf0e52.zip` 与 `payloads/FakeCaptcha-EverythingPersist-PS_7623bd07f235e996.ps1`；`Windows/malicious_samples/raw_archives/FakeCaptcha-ClickFix-PS1_e0dba4d04d87_e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963.zip` 与 `payloads/FakeCaptcha-ClickFix-PS1_e0dba4d04d873773.ps1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：合法 WordPress 站点 `<head>` 注入内联 `data:` 脚本无感触发

* **行为序列与强迫交互**：
  1. 受害企业员工浏览瑞士一家正常运行的休闲娱乐 WordPress 网站；页面所载入的 `22` 个 WordPress 核心与插件脚本均合法，但 `<head>` 区第 146 行被攻击者预先植入 `<script src="data:text/javascript;base64,...">` 标签。
  2. 由于阶段 1 加载器完全以内联 `data:` URI 形式封装于网页源码中，不含任何外部域名或下载 URL，常规基于网络 URL 黑名单的安全设备无法在首跳阻断。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（水坑页面外观保持正常，无显性弹窗）。

![阶段 1 实景（报告原图）：瑞士合法 WordPress 网站源码第 146 行注入的 data:text/javascript 内联 Base64 加载脚本](../assets/report_screenshots/p4_cf/www-trendmicro-com-54f7230fd5_eb3e498b.png)

#### 阶段 2：免 Web3 库直连 BSC 测试网合约并完成反沙箱与 OS 分流

* **行为序列与强迫交互**：
  1. 解码后的阶段 1 脚本借助 `_0x4e2e()` 字符串数组旋转混淆掩护核心字符串，随后在异步 `load_()` 中不依赖外部 `web3.js`，直接向免费公共节点 `bsc-testnet-rpc.publicnode[.]com` 发起 JSON-RPC `eth_call` 请求查询合约 A `get()`（`0x6d4ce63c`），手动解析 EVM ABI 字节切片并配合静默异常吞没（`.catch(() => {})`）动态执行阶段 2 调度器。
  2. 阶段 2 先执行 `isHeadless()`（核验 `navigator.webdriver`、`HeadlessChrome`、`PhantomJS`、`Puppeteer`、`Playwright`、外框零尺寸及浏览器类型共 7 项环境特征）与 `isLocalhost()`（通过 Avast IP 接口排查私有网段）；若命中沙箱或内网环境则在控制台打印 `"stop watching us :)"` 后静默中止。
  3. 对真实终端，脚本读取或写入有效期 2 天的 `cjs_id` UUID Cookie 并轮询合约 D `isGoalReached(uuid)` 确认尚未被感染，随后按 `userAgent` 与 `userAgentData.platform` 分流：Windows 终端拉取合约 B（~43 KB），macOS 终端拉取合约 C。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（后台合约查询与环境筛选对用户透明）。

![阶段 2 实景（报告原图）：反混淆后的阶段 1 load_() 函数，构造 eth_call 请求直连 BSC 测试网合约 A](../assets/report_screenshots/p4_cf/www-trendmicro-com-54f7230fd5_130aac75.png)

#### 阶段 3：高仿 Google reCAPTCHA 复选框按系统弹出分步图文诱开终端

* **行为序列与强迫交互**：
  1. 浏览器内渲染全屏高仿 Google reCAPTCHA 卡片，内置真实 Google 徽标 SVG、`"I'm not a robot"` 复选框及隐私条款/服务条款链接（本地实样 `1882cd2a` 还在点击后启用 `.dimmed` 透明降暗与 `#overlay` 全屏遮罩压低背景视觉权重）。
  2. 受害者勾选复选框瞬间，脚本立即调用 `navigator.clipboard.writeText()`（或隐藏文本域配合 `execCommand('copy')`）向剪贴板写入恶意指令，同时在第二面板展示与当前系统严格匹配的分步操作图文指引：Windows 引导打开 `Win + R` 运行框粘贴回车；macOS 引导依次打开 `Applications > Utilities > Terminal` 并按 `Command + V` 与 `Enter`（macOS 分支同步注入 Yandex Metrika 计数器 `99162160` 统计点击与跳出率）。
* **真实诱骗原话 / 界面文案**：

> **【高仿 Google reCAPTCHA 初始校验卡片文案（Trend Micro 报告与本地实样 `1882cd2a`）】**
> * `"reCAPTCHA Verification"` / `"reCAPTCHA v2"`（英语：“reCAPTCHA 验证” / “reCAPTCHA v2”）
> * `"Please verify that you're not a robot by checking the box below."`（英语：“请勾选下方选框以验证您不是机器人。”）
> * `"I'm not a robot"`（英语：“我不是机器人”）
> * `"This site is protected by reCAPTCHA and the Google Privacy Policy and Terms of Service apply."`（英语：“本网站受 reCAPTCHA 保护，适用 Google 隐私政策和服务条款。”）
>
> **【Windows 端分步快捷键遮罩弹窗文案（实样 `1882cd2a`）】**
> * `"Verification Steps"`（英语：“验证步骤”）
> * `"1. Press Windows Button + R"` / `"2. Press CTRL + V"` / `"3. Press Enter"`（英语：“1. 按下 Windows 键 + R；2. 按下 CTRL + V；3. 按下 Enter 键”）
>
> **【macOS 端分步终端引导文案（Trend Micro 合约 C 解析原话）】**
> * `"Open Terminal application on your Mac (Applications > Utilities > Terminal)"`（英语：“在您的 Mac 上打开终端应用（应用程序 > 实用工具 > 终端）”）
> * `"In the verification window, press Command + V"`（英语：“在验证窗口中按 Command + V”）
> * `"Press Enter on your keyboard to finish"`（英语：“按键盘上的 Enter 键完成”）

#### 阶段 4：WebDAV 内存注入、双窃密木马并发落地与链上转化确认

* **行为序列与强迫交互**：
  1. 在 Windows 端，受害者按图文指示于运行框粘贴回车后，触发 `rundll32.exe` 借助系统 `WebClient` 服务从远程 WebDAV 共享直接无落盘加载非标准后缀 DLL `put34b.camp`，随后向 `chrome.exe` 与 `msedge.exe` 注入远程线程并通过 `_remote_debugging.pyd` 盗取浏览器凭据；在 macOS 端则由 Terminal 执行伪装 macOS Catalina UA 的 `curl` 脚本拉取远端 Shell 载荷。
  2. 随后 `dllhost.exe` 向 `AppData\Local\FileZilla\Data\DC80D99D\` 释放包含 `pythonw.exe` 与加载器 `helper.py` 在内的 `38` 个嵌入式 Python 3.15 文件，同时向 `AppData\Local\Mozilla\Firefox\361e6e66.default\` 落地 `vlc.exe`、`libvlc.dll` 及恶意代理 DLL `libvlccore.dll`（解密其 `.reloc` 节内 `4.29 MB` 载荷），并发部署 `SectopRAT`（拉起隐蔽后台桌面劫持浏览器会话，MediaFire 作为备用回传节点）与 `ACRStealer`。
  3. 攻击者在受害主机上线成功后，向合约 D 调用 `addtoList(string)` 登记基于 Avast IP 接口捕获的受害者公网 IP；浏览器端下一次轮询 `isGoalReached()` 收到 `"yes"` 即自动从 DOM 移除欺诈弹窗，防止对已沦陷终端重复触发诱饵。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：ClearFake 基于 BSC 测试网四合约路由、跨平台 ClickFix 弹窗及 SectopRAT/ACRStealer 并发落地架构](../assets/report_screenshots/p4_cf/www-trendmicro-com-54f7230fd5_a73e213e.png)

---

### 真实样本静态逆向与代码对抗特征

* **零成本测试网链上账本与 ABI 自解析**：攻击者全部部署于零手续费的 BNB Smart Chain 测试网，通过最小化键值合约接口（`set` / `get` / `owner`）实现载荷即时热更新与执行状态上链（合约 D 账本）；客户端载荷手动解析 EVM ABI 偏移与长度字节，消除了外部 Web3 库依赖，显著缩短加载链指纹。
* **跨平台环境门控与高仿 DOM 欺骗机制**：阶段 2/3 通过 7 维无头浏览器检测及公网出口 IP 筛查确保仅真实办公/个人设备呈现诱饵；`1882cd2a` 实样直接热链 Google `gstatic.com` 官方图标并结合阿里云新加坡 OSS 白域托管二阶段文本载荷，利用视觉反差遮罩强迫用户关注快捷键指引。
* **多态二阶段 PowerShell 在野实样特征**：
  * **进程树割裂与延时绕过代理（`96f7d97b`）**：伪造 `"Network Optimization Service v1.7.3"` 注释掩护，先向 `%TEMP%` 写入子脚本再创建一次性计划任务 `OneShotwiv6pw` 立即运行并在 3 秒后自毁删除，彻底割裂运行框父子进程血缘，随后休眠 20 秒并置空默认代理下载落地 `Outline.exe`。
  * **七维硬件指纹 URL 门控与合法工具驻留（`7623bd07`）**：联合采集 `MachineGuid`、系统盘卷号、BIOS 厂商、机型与显卡 `Win32_VideoController` 等 7 项指纹编码嵌入请求路径提交服务端过滤沙箱，验证通过后调用 `VoidTools` `Everything.exe` 官方自启参数驻留。
  * **双层异构编码防重放信标（`e0dba4d0`）**：采用外层 UTF-16LE 与内层 ASCII 双层 Base64 嵌套隐匿真实验证网关（字节解码确认为 `hxxps://swapshome[.]com/verify[.]php`），强依赖上游剪贴板命令传入会话令牌 `idt` 与 `ids` 后方激活后续下发。
* **防御缓解要点**：在网络出口阻断普通浏览器进程访问 `bsc-testnet-rpc.publicnode[.]com` 及异常 `eth_call` 请求，在非 WebDAV 业务终端禁用 Windows `WebClient` 服务并禁止普通用户调用 `Win + R` 运行框；在浏览器与终端行为层协同限制未授权剪贴板写入，重点拦截 `rundll32.exe` 指向 UNC 路径、浏览器进程遭远线程注入及短生命周期一次性计划任务派生外连行为。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Trend Micro: ClearFake Smart Contracts & Cross-Platform Terminal Lure](https://www.trendmicro.com/en_us/research/26/e/smart-contracts-for-command-and-control.html)
* **真实下载样本**：
  * MalwareBazaar 样本检索（`1882cd2a`，`live_malwarebazaar`，SHA-256：`1882cd2a1c88983baf56c539f4957d36aae7f27d5339df7e97c03c807ce2cb79`）：本地归档 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/reCAPTCHA-ClickFix-AliOSS_1882cd2a1c88_1882cd2a1c88983baf56c539f4957d36aae7f27d5339df7e97c03c807ce2cb79.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/reCAPTCHA-ClickFix-AliOSS_1882cd2a1c88983b.htm`（关联解析：`[sample] ClickFix_reCAPTCHA_AlibabaCloud_OSS_Payload_1882cd2a.md`）
  * MalwareBazaar 样本检索（`96f7d97b`，SHA-256：`96f7d97b54a2831d82bf6d0bed7bf8085dcfd22de94dc45a60a1a4dd52826b1e`）：[bazaar.abuse.ch/sample/96f7d97b54a2831d82bf6d0bed7bf8085dcfd22de94dc45a60a1a4dd52826b1e/](https://bazaar.abuse.ch/sample/96f7d97b54a2831d82bf6d0bed7bf8085dcfd22de94dc45a60a1a4dd52826b1e/)；本地归档 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/FakeCaptcha-OneShotTask-PS1_96f7d97b54a2_96f7d97b54a2831d82bf6d0bed7bf8085dcfd22de94dc45a60a1a4dd52826b1e.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/FakeCaptcha-OneShotTask-PS1_96f7d97b54a2831d.ps1`（关联解析：`[sample] Windows_202610_FakeCaptcha_ClickFix_NetOptService_OneShotSchtasks_Outline_PS1_96f7d97b.md`）
  * MalwareBazaar 样本检索（`7623bd07`，SHA-256：`7623bd07f235e9969183d6d4b5069b4689948e3996b04b4c5d39d90cbcbf0e52`）：[bazaar.abuse.ch/sample/7623bd07f235e9969183d6d4b5069b4689948e3996b04b4c5d39d90cbcbf0e52/](https://bazaar.abuse.ch/sample/7623bd07f235e9969183d6d4b5069b4689948e3996b04b4c5d39d90cbcbf0e52/)；本地归档 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/FakeCaptcha-EverythingPersist-PS_7623bd07f235_7623bd07f235e9969183d6d4b5069b4689948e3996b04b4c5d39d90cbcbf0e52.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/FakeCaptcha-EverythingPersist-PS_7623bd07f235e996.ps1`（关联解析：`[sample] Windows_202610_FakeCaptcha_HWFingerprintURLGating_VoidToolsEverythingPersist_PS1_7623bd07.md`）
  * MalwareBazaar 样本检索（`e0dba4d0`，SHA-256：`e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963`）：[bazaar.abuse.ch/sample/e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963/](https://bazaar.abuse.ch/sample/e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963/)；本地归档 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/FakeCaptcha-ClickFix-PS1_e0dba4d04d87_e0dba4d04d8737733a34c47d9fac2476b7d4f1c1896b7a760a3ad1adf1eed963.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/FakeCaptcha-ClickFix-PS1_e0dba4d04d873773.ps1`（关联解析：`[sample] Windows_202612_FakeCaptcha_ClickFix_k7zq2m_DoubleBase64_JSONCallback_PS1_e0dba4d0.md`）
