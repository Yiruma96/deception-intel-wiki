# [事件] 搜索广告寄生 claude.ai 共享对话与伪 ChatGPT 桌面版投递 FakeAgent 与 Odyssey 木马

* **攻击类型**：ClickFix 命令诱导与仿冒 AI 桌面应用恶意投递（搜索广告寄生可信平台、品牌拼写仿冒 TypoPrompting、ClickFix 终端/运行框指令诱导与白加黑 DLL 侧加载）
* **活跃时间与地区**：2025-05 至 2026-11（集中爆发于 2026-04 至 2026-07）· 全球 Windows 与 macOS 用户（Trend Micro 追踪的 Claude 广告波次中亚太区受害流量占比 67.2%–67.4%，中国台湾居首占 30.5%/772 次，其次为日本 201 次、新加坡 188 次，波及马来西亚、印度、法国、意大利）· 量化指标：Trend Micro 记录 6 波次共 106 个唯一恶意主机名（92 个 `*.gitlab.io` 子域 + 波次 5/6 至少 106 个 `claude.ai/share/` ID）及超 2,000 名受害者；Huntress 记录 2026-07-21 至 22 日波及 29 家机构，单个公开 Artifact 页面浏览达 7,100 次；Island 追踪到 27 个 AI 品牌的 186 个拼写仿冒域名、211 个入口域名（550 条扫描记录）、191 个安装落地页域及 30 个同源搜索劫持扩展（17 个仍在架扩展合计声明 972,000 名用户）
* **涉事软件与样本**：
  * **被滥用可信平台与仿冒域名**：`claude[.]ai/share/<uuid>`（最热分享 ID `498818d9-1ddc-4fbb-9fa7-56dfb84840b0`）、`claude[.]ai/public/artifacts/ca456f1f-44c0-42af-b329-4f1c7534a877`、92 个 `*.gitlab.io` 子域（`claude-code-app.gitlab[.]io`、`chatgpt-codex.gitlab[.]io`、`perplexity-platform.gitlab[.]io`、`mac-clean-storage.gitlab[.]io` 等）；ChatGPT 仿冒站 `openew[.]app`、`chatlgpt[.]com`；重定向与分发域 `claude.ai.download-app[.]us`、`downloading-api.it[.]com`、`a11[.]click`、`xml.securetrackingnode[.]com`、`biomimicrydevtech[.]buzz`、`blockchainfuturedev[.]buzz`、`deezyj[.]com`、`netguardsite[.]com`、`netguardprotect[.]com`、`quickflashtool[.]com`；AI 拼写仿冒域 `cloude[.]ai`、`ckaude[.]ai`、`deepceek[.]com`、`copiot[.]com`、`elevenlebs[.]io`、`vocie[.]ai`、`preplexity[.]ai`、`maccl0ude[.]com`、`midj0urney[.]org`、`deepsek[.]icu`
  * **伪装载体与合法白文件**：仿冒安装包 `Chat_GPT.exe`（`c9e0e6985dca3a179c9bdea4e7b38f7dc57fe00ecedc2fd634256fc53bf2de2d`）、`ChatGpt.dmg`（`c0919e1999eaee67e67aeda0287722775afb04e9a9a0f727928b4d11265fb70b`）；正常签名白文件 `ClaudeDesktop.exe` / `DockerDesktop.exe`（JetBrains `jcef_helper.exe`，`f8acb8f5cf88b77a4c27d7fd6856aa299bb178e85f9963c2fbd447d818da3ed0`）、`sslconf.exe`（IBM SPSS 二进制，`fd826215add30c1319eefa291b6eaf8ddfa7720cfe816c49aef6fe8a88de7939`）；微软商店签名劫持应用 `Net Guard` 1.0.9.0（`9MX3CH3BQ44Q` / `bdddb50204d6867b4bd73d9cfe93cbc98c4518342da104e4608f04e675ac6cb3`）、`Privacy Keeper` 1.0.10.0（`9N1B4VPCS2S2` / `a052b63e9c358c8911c17d1f58cce00949791f103fcf74f6057863d681c52301`）、`MyFlixly Browser` 1.0.10.0（`9PG42QDLFW8T` / `51d577c84e50657d6cacf0e7738c9539ee4f39f76838423c682ad0dadc8e2d87`）；浏览器扩展 ID `lihnhjjcdlfdomjliljlommppbfacmbj`、`nlmpdomhofmjdidcghodlgneobojdjfm`
  * **恶意家族、载荷哈希与 C2**：`MacSync Stealer`（`loserrq0j1sha8[.]com`）；`Odyssey Stealer`（AMOS 分支，C2 `192[.]253[.]248[.]181`、`172[.]94[.]9[.]250`）；Windows `Chat_GPT.exe` 荷载（C2 `188[.]137[.]246[.]189`）；`FakeAgent` 恶意 DLL `libcef.dll`（`26bae4d7012bf59847ab4036a065419c3d4ca47e020479f55b3b2c6d0d21394a`）、`tempdir.dll`（`1cd58cfba596da296ab1878d74023e00c399345a1b6c2a0e5446c53563f4e3bb`）及 `SectopRAT`（`1fe3646d27d286db8123297e06ae7badf3e26f352a04f91b6d82c28869a91664`，C2 `2.24.131[.]246`、备用域 `5ca8758c-02d0-4a72-89c8-d468b66dda41[.]com`、以太坊 BSC EtherHiding 合约 `0xc1907d7be91f95903ad66d775c397302e7dd9228` 与 `0xe012d0f34cde9b870e9d9ed566ea5f8fd9b92228`）；ClickFix 十进制 IP 荷载源 `185.138.88[.]3`（`3112851459` / `W901.ps1`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索广告寄生与 AI 域名拼写截流

* **行为序列与强迫交互**：
  1. **搜推广告直接指向真域名（寄生 Claude）**：攻击者投放 Google Ads 与 Bing 搜索赞助广告，拦截「claude」「claude download」「CLAUDE DESKTOP APP」及 ChatGPT Codex、Perplexity、Cursor、JetBrains 等开发者关键词；早期（2026-04）引导至 `*.gitlab.io`，自 2026-05-06 起全面转为直接指向真实域名 `claude.ai/share/<uuid>` 或 `claude.ai/public/artifacts/<uuid>`，使安全网关、HTTPS 证书校检与安全浏览信誉拦截完全失效。
  2. **高仿桌面下载站（ChatGPT 双平台）**：攻击者以约 \$15/年注册启用强制 HTTPS 的 `.app` 域 `openew[.]app`，通过搜索广告、SEO 投毒及 Discord/Telegram 社群引流搜索「ChatGPT download」的首次安装用户。
  3. **AI 域名拼写截流（TypoPrompting）**：当用户输入 `cloude[.]ai`、`ckaude[.]ai`、`deepceek[.]com`、`elevenlebs[.]io`、`preplexity[.]ai` 等相邻键误触/换位/漏字符域名时，停放页将其送入 TDS（`xml.securetrackingnode[.]com` → `biomimicrydevtech[.]buzz`），依据国家、OS、浏览器指纹与 MD5 工作量证明筛选后路由至定向诱饵页。
* **真实诱骗原话 / 界面文案**：

> **【寄生 claude.ai 共享对话的伪官方支持标题与落款】**
> * `"Shared by Apple Support"`（由 Apple 支持分享）
> * `"Running Claude Code on Mac"`（在 Mac 上运行 Claude Code）
> * `"Clearing disk space on macOS"`（清理 macOS 磁盘空间）
> * `"Corda Team"`（Corda 团队）
>
> **【Claude 公共 Artifact 页自带免责声明（被伪装页借用合法域名背书）】**
> * `"Content is user-generated and unverified."`（内容由用户生成且未经验证。）

#### 阶段 2：多形态诱导交互与载荷投递（ClickFix / 仿冒下载 / 伪安全检查）

* **行为序列与强迫交互**：
  1. **macOS 共享对话 ClickFix**：`claude.ai/share/` 页面以「Apple Support」排查故障或安装 Claude Code 的口吻，诱导用户打开「Terminal（终端）」粘贴并运行单行 Base64 解码与远端脚本拉取指令。
  2. **Windows Artifact 伪桌面下载**：`claude.ai/public/artifacts/` 内嵌仿冒 Claude Desktop/Cowork 界面，用户点击下载按钮后外跳至 `claude.ai.download-app[.]us` → `downloading-api.it[.]com/html/claude/win`，落地伪装安装包 `ClaudeDesktop.exe`（实为正常签名 `jcef_helper.exe` 搭配恶意 `libcef.dll`）。
  3. **ChatGPT 双平台克隆下载**：`openew[.]app` 复制正版 `chatgpt.com/download/` 深色视觉布局并按系统分流——点击 Windows 下载 `Chat_GPT.exe`（Inno Setup + Electron 壳），点击 macOS 下载 `ChatGpt.dmg`（Odyssey Stealer）。
  4. **TypoPrompting 三路分流**：Windows 路线解码渲染多语种（英/德/法/西/意/葡）仿冒 Cloudflare 验证页并静默写入剪贴板，引导按 `Win + R` 粘贴回车执行远端 PowerShell 加载器；另一路线跳转 `netguardsite[.]com` 伪「Security Check」诱导安装微软商店签名应用 Net Guard；第三路线跳转 `quickflashtool[.]com` 诱导安装无权限声明的 Chrome 搜索劫持扩展。
* **真实诱骗原话 / 界面文案**：

> **【openew.app 高仿 ChatGPT 下载页文案】**
> * `"Download ChatGPT for desktop"`（下载 ChatGPT 桌面版）
> * `"Chat about email, screenshots, files, and anything on your screen."`（针对电子邮件、屏幕截图、文件以及屏幕上任何内容展开对话。）
> * `"macOS"` / `"Windows"` / `"Download Chrome extension >"`（下载按钮与扩展入口）
>
> **【FakeAgent 伪装 Artifact 交互引导（原文转述）】**
> * 界面伪装为「Claude Desktop / Cowork」官方下载页并展示醒目的 `"Download"` 按钮诱导外跳下载。
>
> **【TypoPrompting 仿冒页面标签（原文转述）】**
> * Windows 路线展示仿冒 Cloudflare 人机验证页引导打开「运行」对话框粘贴执行；macOS 路线展示伪终端/安全更新页（部分历史页于 `maccl0ude[.]com` 播放操作指引视频）；Net Guard 路线展示伪 `"Security Check"`（安全检查）提示页。

![阶段 2 实景（报告原图）：正版 ChatGPT 官方下载页（chatgpt.com/download）对照图](../assets/report_screenshots/p4_cf/www-malwarebytes-com-9596392e9a_4b919dfa.png)

![阶段 2 实景（报告原图）：高仿 ChatGPT 下载钓鱼站点 openew.app 页面实景](../assets/report_screenshots/p4_cf/www-malwarebytes-com-9596392e9a_a75e7a75.png)

#### 阶段 3：端内强迫交互、沙箱反制与潜伏解密

* **行为序列与强迫交互**：
  1. **macOS 仿冒锁屏密码连环校检**：运行 `ChatGpt.dmg` 内的 Odyssey Stealer 后，先尝试通过目录服务静默校验密码；失败则弹出带锁形图标的高仿 macOS 系统对话框索要开机密码，并将输入明文回送系统命令校验，直至通过以解锁后续 `sudo` 提权。
  2. **Windows 伪人机验证与隐藏指令执行**：`Chat_GPT.exe` 启动后弹窗展示 CAPTCHA 确认当前为真实用户操作，同时释放组件至 `%APPDATA%\LeronApplication` 并以标准输入管道模式拉起隐藏 PowerShell；ClickFix 路线则通过十进制 IP 混淆（`3112851459`）拉取 `W901.ps1` 并静默执行。
  3. **macOS 键盘布局规避**：`claude.ai/share/` 引流加载的 `loader.sh` 首先检测系统是否启用俄语键盘布局/输入法，若匹配（`IS_CIS=TRUE`）则立即终止，否则拉取 `MacSync` 窃密器。
  4. **FakeAgent 显存门控与 GPU 着色器解密**：落地持久化的 `sslconf.exe` 侧载 `tempdir.dll`，枚举 DXGI 显卡适配器（过滤 QEMU/VMware 特征与小于 1GB 显存环境）并执行计算着色器耗时检测；仅当认定为真实物理机时，才在 GPU 着色器内对密文载荷 `appcfg.dat` 解密释放 .NET `SectopRAT`。
  5. **商店签名应用静默倒计时授权**：`Net Guard` 欢迎页倒计时 30 秒后自动提交启用浏览器同步，未提示任何搜索与配置篡改行为。
* **真实诱骗原话 / 界面文案**：

> **【Odyssey Stealer 伪造 macOS 系统密码弹窗原话】**
> * `"Please enter device password to continue"`（请输入设备密码以继续）
>
> **【伪 ChatGPT 客户端端内人机验证（原文转述）】**
> * 伪造的 `Chat_GPT.exe` 启动后弹出 `"CAPTCHA"` 验证框确认由真实交互用户运行，以规避无交互自动化分析环境。

#### 阶段 4：凭据窃取、加密钱包替换与远控劫持

* **行为序列与强迫交互**：
  1. **macOS 窃密与钱包应用掉包**：`Odyssey Stealer` 复制 macOS 钥匙串，收割 12 款 Chromium 浏览器、Firefox 与 Waterfox 的 Cookie 及密码、Telegram 会话，扫描 16 类钱包目录并检索桌面/文档中的 `.wallet`、`.seed`、`.key`、`.kdbx` 敏感文件；随后从第二台服务器拉取木马化 `Ledger Live`、`Ledger Wallet` 与 `Trezor Suite`，借助阶段 3 捕获的密码通过 `sudo`（或无密码时回退 `rm -rf`）直接删除并替换正版钱包客户端。`MacSync` 亦同步窃取浏览器凭据、SSH 密钥与钱包文件。
  2. **Windows 远控与多模态浏览器劫持**：`SectopRAT` 解析以太坊 BSC 链上最新交易获取实时 C2（`2.24.131[.]246`），提供 HVNC 隐蔽桌面并窃取银行卡、密码、FTP、Discord 及聊天凭据；`Net Guard`（`buntai-sdk`）在用户空闲时利用 UI Automation 与模拟输入篡改 Chrome/Firefox 默认搜索引擎，并通过 DevTools `Runtime.evaluate` 执行下发脚本；搜索劫持扩展则通过清单文件将地址栏搜索流向 `find.flashysearches[.]com`，拦截内网主机名与工作检索内容。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **双层 DLL 侧加载与 VMProtect 壳（FakeAgent）**：第一阶段利用 JetBrains 正常签名程序 `jcef_helper.exe`（伪名 `ClaudeDesktop.exe` / `DockerDesktop.exe`）侧载加了 VMProtect 壳的 `libcef.dll`；第二阶段在 `%APPDATA%\Roaming\Microsoft\EdgeUpdate\Install\` 落地 IBM SPSS 正常签名程序 `sslconf.exe`，侧载未加 VMProtect 壳但具备 GPU 硬件反分析的 `tempdir.dll`。
* **GPU 着色器黑盒解密与反虚拟机门控（`tempdir.dll`）**：
  * 经 DXGI 接口检索硬件厂商 ID（排查 `0x1234` QEMU、`0x15AD` VMware 等虚拟化适配器）、校验显存分配大于等于 1GB，并对计算着色器执行耗时测速，以此过滤云沙箱。
  * 载荷 `appcfg.dat` 脱离传统 CPU 加密 API，交由内嵌于 26,536 字节 DXBC 文件的 DirectX SM5 计算着色器执行加密，静态拆解证实其为修改了第 3 行 `MixColumns` 运算的定制化 `AES-256-CTR` 算法，规避常规反编译与 API Hook 监控。
* **EtherHiding 链上弹性 C2（`libcef.dll` / `SectopRAT`）**：将加密后的 C2 地址托管于以太坊 BSC 合约（`0xc1907d7be91f95903ad66d775c397302e7dd9228` 与 `0xe012d0f34cde9b870e9d9ed566ea5f8fd9b92228`），恶意组件通过查询链上交易动态解密并轮换远控节点，使传统域名/IP 封堵难以根除；历史交易溯源最早可至 2025-05-30。
* **十进制 IP 混淆与无落盘管道执行（ClickFix / `Chat_GPT.exe`）**：ClickFix 下载路径将点分十进制 IP `185.138.88[.]3` 编码为单整数 `3112851459` 绕过基于正则与 URL 特征的网关拦截，配合隐藏窗口及执行策略绕过参数加载二阶段脚本；`Chat_GPT.exe`（Inno Setup + Electron）通过 PowerShell 标准输入管道（`-Command -`）在内存执行载荷指令。
* **零代码清单搜索劫持与商店包劫持引擎（`buntai-sdk`）**：微软商店签名 Tauri 应用内置 `buntai-sdk`（检测调试器及企业浏览器管控策略，支持 DevTools 远程脚本执行与空闲 UI 自动化劫持）；Chrome 搜索劫持扩展无需声明任何权限或嵌入可执行 JS 代码，仅凭扩展清单配置即可静默覆盖默认搜索引擎。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Malwarebytes: Fake ChatGPT download site openew.app infects Windows and Mac users with Odyssey Stealer (2026-05)](https://www.malwarebytes.com/blog/threat-intel/2026/05/fake-chatgpt-download-site-infects-windows-and-mac-users-with-malware)
  * [Trend Micro: claude.ai Shared Chat Abused in Malvertising Delivering MacSync Stealer (2026-06)](https://www.trendmicro.com/en_us/research/26/f/claudeai-shared-chat-abused-in-malvertising.html)
  * [Huntress: FakeAgent — Claude Desktop Malvertising via Public Artifacts Ends in .NET RAT (2026-07)](https://www.huntress.com/blog/fakeagent-claude-desktop-malvertising-ends-in-dotnet-rat)
  * [Island Security Research: TypoPrompting — From AI Domain Typos to ClickFix Malware (2026-11)](https://www.island.io/blog/typoprompting-from-ai-typos-to-malware)
