# [事件] ClearFake 滥用BSC智能合约托管加密假Turnstile与ClickFix攻击

* **攻击类型**：ClickFix 命令诱导与链上抗下架分发（`EtherHiding`） · 滥用币安智能链（BSC）合约托管加密假 Cloudflare Turnstile / reCAPTCHA 诱导终端执行窃密
* **活跃时间与地区**：2023-07（早期假浏览器更新出现）→ 2023-10（首次引入 BSC EtherHiding）→ 2024-05/06（启用 ClickFix 弹窗，覆盖 44 种语言）→ 2024-07（Sekoia 观测日均约 `200,000` 独立访客暴露于该诱饵）→ 2024-11-24 至 2025-02-26（Sekoia 2025-03 测绘 Censys 发现超 `9,300` 个被篡改合法站点，研判实际波及数万网站）→ 关联在野变体延续至 2026-04/09/10 · 波及全球多语种桌面互联网用户；公开报告未披露具体涉案经济损失金额
* **涉事软件与样本**：
  * **恶意框架与终端窃密器**：`ClearFake`（`EtherHiding` 链上投递框架）、`Emmenhtal Loader v2`（伪装 `.mp4`/`.mp3`/`.m4a`/`.bmp`/`.vsdx`/`.psd`/`.xll` 载荷）、`Lumma Stealer`、`Vidar Stealer`、`Stealc`、`AMOS Stealer`（macOS）；2026 关联实样涵盖 `ACRStealer`（`729f917a` / `a826b9cc`）与动态 API ClickFix 模板（`f678e909`）
  * **BSC 智能合约钱包与 ABI 接口**：入口钱包 `0x9179dda8B285040Bf381AABb8a1f4a1b8c37Ed53`（合约 `0x8bd8470f...` 与 `0xa8e3378b...`，定义 `orchidABI` / `orchidAddress` / `merlionABI` / `merlionAddress`）；二阶段逻辑钱包 `0x8FBA1667BEF5EdA433928b220886A830488549BD`（方法 ID `0x9f7a7126` `tokyoSkytree`、`0xa98b06d3` `ginzaLuxury`、`0x1ba79aa2` `shibuyaCrossing`、`0x416f2896` `akihabaraLights`、`0xa76e7648` `asakusaTemple`；Cookie 键 `data-ai-collecting-shown`）；配置与命令钱包 `0x53fd54f55C93f9BCCA471cD0CcbaBC3Acbd3E4AA`（`merlionABI` 方法：`0xda4c3e46` 状态 `OPEN`/`CLOSE`、`0x167d1c4b` AES 密钥、`0x4128180a` 加密页面 URL、`0x67685e3e` ClickFix 命令）
  * **涉诈托管与 C2 基础（已去活）**：加密诱饵主要托管于 Cloudflare Pages（如 `tour-agency-media.pages[.]dev/`、`human-verify-7u.pages[.]dev/`、`recaptcha-verify-me-1c.pages[.]dev/`、`microsoft-dns-reload-1r.pages[.]dev`）及 Backblaze B2（`f003.backblazeb2[.]com/file/skippp/uu.html`）；伪音视频下载源（如 `start.cleaning-room-device[.]shop/sha589.m4a`、`ai.fdswgw[.]shop/one.mp4`、`ty.klipxytozyi[.]shop/kangarooing.bmp`、GitHub 载荷 `raw.githubusercontent[.]com/Vincent-48/html/refs/heads/master/page.txt` / `TestLAB.exe` 与 Vidar C2 `lapkimeow[.]icu/run`）
  * **关联本地实样与 SHA-256**：`f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17`（`ClickFix-ServerSide-DynamicAPI`，`25,230` B，俄语注释 4 步状态机 HTML，端点 `/get_captcha_text`、`/captcha_click`）；`5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46`（`ClearFake-AzureTeam2026-PS1`，`1,411,630` B，伪造 `Microsoft Azure Team` `Windows Update Assistant`）；`729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a`（`ClearFake-FakeASAR-PyLoader`，`534,730` B，伪装 `app2.asar` 实为压缩 Python 字节码）；`a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f`（`ClearFake-ACRStealer-PS1`，`370,708` B，`stage2_decoded.ps1`）
  * **本地样本总库路径**：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-ServerSide-DynamicAPI_f678e909972a_f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17.zip` 与 `payloads/ClickFix-ServerSide-DynamicAPI_f678e909972aa6e5.html`；`Windows/malicious_samples/raw_archives/ClearFake-AzureTeam2026-PS1_5d05c8ae987c_5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46.zip` 与 `payloads/ClearFake-AzureTeam2026-PS1_5d05c8ae987c36c6.ps1`；`Windows/malicious_samples/raw_archives/ClearFake-FakeASAR-PyLoader_729f917a016d_729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a.zip` 与 `payloads/ClearFake-FakeASAR-PyLoader_729f917a016df231.js`；`Windows/malicious_samples/raw_archives/ClearFake-ACRStealer-PS1_a826b9cc584b_a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f.zip` 与 `payloads/ClearFake-ACRStealer-PS1_a826b9cc584bd8c9.ps1`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：入侵合法 WordPress 站点注入 Web3 初始加载器

* **行为序列与强迫交互**：
  1. 攻击者预先攻陷超 `9,300` 个合法网站（主要为 WordPress 站点），向页面植入一段短小精悍的 JavaScript 代码；日常约 `200,000` 名独立访客浏览这些正常网站时即无感触发感染流程。
  2. 植入脚本引入合法外部依赖 `web3.min.js`、`pako.min.js` 与 `crypto-js.min.js`，随后向币安智能链公共节点（`https://bsc-dataseed.binance.org/`）查询入口钱包 `0x9179dda8B285040Bf381AABb8a1f4a1b8c37Ed53`，解码返回的 base64+gzip 字符串并在内存中执行二阶段脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段在后台无感执行，前端仍显示正常网站内容）。

![阶段 1 实景（报告原图）：被黑 WordPress 站点注入的 ClearFake 初始加载脚本，通过 web3 与 pako 查询 BSC 入口合约](../assets/report_screenshots/p4_cf/www-sekoia-com-89b43a2240_b563175c.png)

#### 阶段 2：链上读取合约 ABI、探测访客环境并 AES-GCM 解密假验证页

* **行为序列与强迫交互**：
  1. 二阶段代码从入口合约解析出新钱包地址 `0x8FBA1667...` 与 `0x53fd54f5...`，先检查或设置 Cookie `data-ai-collecting-shown`，并依据浏览器 `User-Agent` 指纹识别访客操作系统与浏览器类型（Chrome、Firefox、Opera 等 44 种语言配置）。
  2. 校验通过后，脚本调用 `merlionABI` 读取状态开关（`OPEN`）、AES 密钥（`0x167d1c4b`）及托管于 Cloudflare Pages 的加密 HTML 网址（`0x4128180a`）；下载密文后提取前 12 字节作为 IV 与 GCM 标签执行 AES-GCM 解密，将模板占位域 `example[.]net` 替换为当前受感染网站的真实域名，再创建全屏 `iframe` 覆盖整个页面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段为全屏欺诈覆盖层加载前的链上解密过程）。

![阶段 2 实景（报告原图）：BSC 智能合约原始十六进制 Input Data 与 Base64+GZip ABI 数据结构剖析](../assets/report_screenshots/p4_cf/www-sekoia-com-89b43a2240_d1fffeb4.png)

#### 阶段 3：假 Turnstile / 9 宫格 reCAPTCHA 故意报错并劫持剪贴板诱导执行

* **行为序列与强迫交互**：
  1. 2025-02 变体在两种逼真视觉诱饵间高频轮换：第一类是高仿 Cloudflare Turnstile 校验页，刻意设计为需用户**连续两次点击完成验证**后才弹出“IP 异常活动、自动验证失败”报错，借连续故障增强可信度；第二类是高仿 Google reCAPTCHA 9 宫格图片验证（固定要求选出含汽车的 3 张图片），无论如何选择均必触发网络 DNS 异常报错。
  2. 当用户触发报错界面时，前端脚本通过方法 ID `0x67685e3e` 从 BSC 合约实时拉取（或于 2025-02-25 后回迁至加密 HTML 内置、亦或如实样 `f678e909` 由 `/get_captcha_text` 动态下发）ClickFix 命令写入系统剪贴板，命令末尾刻意附加虚假注释（如 `# "Restart DNS service in the Microsoft Windows system"` 或 `# "I am not a robot: Cloudflare Verification ID: 715921"`），引导受害者按 `Win + R` → `Ctrl + V` → `Enter` 手动执行。
* **真实诱骗原话 / 界面文案**：

> **【假 Cloudflare Turnstile 异常活动报错文案】**
> * `"Our security system has identified irregular web activity originating from your IP address. Automated verification attempts have failed, and we were unable to confirm that you are a legitimate user."`（英语：“我们的安全系统检测到源自您 IP 地址的异常网页活动。自动验证尝试已失败，我们无法确认您是合法用户。”）
>
> **【假 Google reCAPTCHA 9 宫格 DNS 故障与运行框指引文案】**
> * `"Verification Failed – Network Error"`（英语：“验证失败——网络错误”）
> * `"The network DNS might be unstable, causing errors."`（英语：“网络 DNS 可能不稳定，从而导致错误。”）
> * `"To fix this:"` -> `"Press Windows + R"` / `"Press CTRL + V"` / `"Press Enter."`（英语：“修复方法：按 Windows + R；按 CTRL + V；按 Enter。”）
>
> **【本地动态 API 关联实样 `f678e909` 四步状态机文案】**
> * `"Checking if you are human. This may take a few seconds."` / `"Verify you are human by completing the action below."` / `"I'm not a robot"`（英语：“正在检查您是否为真人，这可能需要几秒钟。” / “请完成以下操作以验证您是真人。” / “我不是机器人”）
> * `"To better prove you are not a robot, please:"` -> `"1. Press & hold the Windows Key + R."` / `"2. In the verification window, press Ctrl + V."` / `"3. Press Enter on your keyboard to finish."`（英语：“为更好地证明您不是机器人，请：1. 按住 Windows 键 + R；2. 在验证窗口按 Ctrl + V；3. 按键盘 Enter 键完成。”）
> * `"✅ \"I am not a robot – Booking Verification ID: <6位随机数字>\""`（英语：“✅ ‘我不是机器人 – Booking 验证编号：<6 位随机数字>’”）

![阶段 3 实景（报告原图）：ClearFake 链上合约架构、加密页面解密流与假 reCAPTCHA DNS 报错弹窗界面](../assets/report_screenshots/p4_cf/www-sekoia-com-89b43a2240_d6feffa5.png)

#### 阶段 4：伪装音视频外链执行 Emmenhtal Loader 并落地窃密载荷

* **行为序列与强迫交互**：
  1. 用户在运行框粘贴回车后，高度混淆的命令行调用 `mshta.exe` 加载后缀伪装为 `.mp4`/`.mp3`/`.m4a` 的远程脚本，触发 `Emmenhtal Loader v2` 多阶段载荷链：依次完成内嵌十六进制 JS 提取、ASCII 常量偏移解码（减 `116`）、PowerShell AES 解密，以及下载约 `17 MB` 伪装为 `.bmp` 的混淆脚本绕过 AMSI。
  2. 最终载荷落地 `Lumma Stealer` 或 `Vidar Stealer` 窃取系统凭据与钱包资产；而在 2026 年同类关联实样中，末端载荷进一步演进为伪造微软 Azure 团队 `Windows Update Assistant` 的 `1.41 MB` 注释稀释脚本（`5d05c8ae`）、伪装 Electron `app2.asar` 归档的压缩 Python 字节码内存加载器（`729f917a`）以及 `ACRStealer` 自定义 85 字符表跨进程注入脚本（`a826b9cc`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Web3 智能合约 ABI 隐蔽编排（`EtherHiding`）**：ClearFake 通过 `orchidABI` 与 `merlionABI` 将二阶段 JS 模块、AES-GCM 密钥（12 字节前缀复用为 IV 与认证标签）、Cloudflare Pages 密文 URL 及 ClickFix 命令拆散存放在 BSC 合约事务 `Input Data` 中（以 Solidity 32 字节偏移规范封装 `H4sI` 开头的 base64+gzip 数据），并由 `teaCeremony()` 等函数在内存中完成解压与求值，使传统域名黑名单与页面静态关键字扫描失效。
* **多态四级脱壳与无文件加载实样矩阵**：
  * **动态 API 四步状态机前端（`f678e909`）**：源码含俄语开发注释与 `['step0','step1','step2','step3']` 状态流，通过 `X-CSRF-Token` 保护的 `/get_captcha_text` 与 `/captcha_click` 接口按需注入剪贴板命令并劫持全局 `copy` 事件，静态页面无硬编码恶意命令行。
  * **超大规模伪装注释稀释与重管道（`5d05c8ae`）**：以伪造 `Microsoft Azure Team` 帮助文档和海量空转 `Write-Verbose` 运维日志将脚本稀释至 `1.41 MB`，通过位宽校验与隐藏 stdin 重管道（`-Command -`）适配 `32/64` 位宿主，并以 `DefinePInvokeMethod` 动态反射系统 API 完成无文件注入。
  * **跨格式伪装与无痕跨进程注入（`729f917a` / `a826b9cc`）**：前者将 `628,122` B 的 Python 字节码载荷经 `gzip + marshal` 伪装成 Electron `app2.asar` 并在内存中解析 PE 结构切换可执行权限；后者以定制 85 字符表替代 Base64，通过内存遍历 `kernel32.dll`/`kernelbase.dll` 导出表哈希定位 API 后挂起注入 `MicrosoftEdgeUpdate.exe`/`rundll32.exe`，并在收尾执行 `[Array]::Clear` 抹除内存痕迹。
* **防御缓解要点**：在网络边界审计并拦截浏览器进程向非业务区块链公共节点（如 `bsc-dataseed.binance.org`）发出的异常 `eth_call` 请求；在端侧拦截浏览器触发剪贴板覆写后紧邻经 `Win + R` 启动 `mshta.exe`、`powershell.exe` 加载伪装媒体后缀资源，以及跨位数重管道和挂起注入合法进程等行为链。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ClearFake's New Widespread Variant: Increased Web3 Exploitation for Malware Delivery - Sekoia](https://www.sekoia.com/blog/clearfakes-new-widespread-variant-increased-web3-exploitation-for-malware-delivery)
* **真实下载样本**：
  * MalwareBazaar 样本检索（`f678e909`，SHA-256：`f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17`）：[bazaar.abuse.ch/sample/f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17/](https://bazaar.abuse.ch/sample/f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17/)；本地归档 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/ClickFix-ServerSide-DynamicAPI_f678e909972a_f678e909972aa6e57156b7543bed6e10438621a76b738d20f58a79e3455b6c17.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/ClickFix-ServerSide-DynamicAPI_f678e909972aa6e5.html`（关联解析：`[sample] Web_202604_ClickFix_Russian4Step_CSRF_DynamicAPI_Captcha_f678e909.md`）
  * MalwareBazaar 样本检索（`5d05c8ae`，SHA-256：`5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46`）：[bazaar.abuse.ch/sample/5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46/](https://bazaar.abuse.ch/sample/5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46/)；本地归档 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClearFake-AzureTeam2026-PS1_5d05c8ae987c_5d05c8ae987c36c61344ec7f51bc4620059ad8f40b2629ba6595a24d67f6ec46.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClearFake-AzureTeam2026-PS1_5d05c8ae987c36c6.ps1`（关联解析：`[sample] Windows_202609_ClearFake_WindowsUpdateAssistant_141MB_AzureTeam2026_BitnessAutoPipe_PS1_5d05c8ae.md`）
  * MalwareBazaar 样本检索（`729f917a`，SHA-256：`729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a`）：[bazaar.abuse.ch/sample/729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a/](https://bazaar.abuse.ch/sample/729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a/)；本地归档 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClearFake-FakeASAR-PyLoader_729f917a016d_729f917a016df231164a233c20538f4c2927af811e3fe1bc226c2eb548353a6a.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClearFake-FakeASAR-PyLoader_729f917a016df231.js`（关联解析：`[sample] Windows_202610_ClearFake_ACRStealer_FakeElectronASAR_GzipMarshalPy_VirtualProtect_729f917a.md`）
  * MalwareBazaar 样本检索（`a826b9cc`，SHA-256：`a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f`）：[bazaar.abuse.ch/sample/a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f/](https://bazaar.abuse.ch/sample/a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f/)；本地归档 `样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/raw_archives/ClearFake-ACRStealer-PS1_a826b9cc584b_a826b9cc584bd8c95e2778eb52e58e252f006b183d0cdc87de245b96faec4a6f.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Windows/malicious_samples/payloads/ClearFake-ACRStealer-PS1_a826b9cc584bd8c9.ps1`（关联解析：`[sample] Windows_202610_ClearFake_ACRStealer_Stage2Decoded_ASCIIArmor_MemWipe_PS1_a826b9cc.md`）
