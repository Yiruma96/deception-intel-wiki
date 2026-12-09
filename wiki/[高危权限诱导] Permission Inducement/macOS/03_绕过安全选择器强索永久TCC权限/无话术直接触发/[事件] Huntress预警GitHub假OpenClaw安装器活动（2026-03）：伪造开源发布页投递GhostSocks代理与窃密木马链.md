# [事件] Huntress预警GitHub假OpenClaw安装器活动（2026-03）：伪造开源发布页投递GhostSocks代理与窃密木马链

* **攻击类型**：高危权限诱导 · 伪造开源仓库与 AI 搜索投毒双端窃密及代理木马投递
* **活跃时间与地区**：2026 年 2 月 2 日至 2 月 10 日主活动期（2026-02-09 捕获实网终端感染，通报后 8 小时内被 GitHub 下架；2026 年 3 月发布预警，关联同伙账号于 2025-12-24 至 2026-02-11 持续搭建同类假安装器） · 面向全球开发者与桌面用户（无特定行业限制） · 未披露总感染数，披露 4 个关联恶意 GitHub 组织/仓库
* **涉事软件与样本**：仿冒开源 AI 助手 `OpenClaw`（曾用名 `Clawdbot`、`Moltbot`）、`SimpleClaw`、`ComfyUI`；源码盗用自 Cloudflare `moltworker`；恶意 GitHub 组织/仓库：`openclaw-installer/OpenClaw-Installer`、`puppeteerrr/dmg`（macOS）、`molt-bot/openclaw-trading-assistant`、`simple-claw/simpleclaw`（`JSfOMGi2`）、`ComfyUI-easy/ComfyUI-auto-installer`（`pblockbDerp4`）、`install-openclaw/openclaw-installer`（`wgodbarrelv4`）；恶意家族：`Stealth Packer`（Rust 加载器，互斥体 `Global\StealthPackerMutex_9A8B7C`）、`Vidar`、`PureLogs Stealer`、`GhostSocks` 住宅回连代理（互斥体 `Global\{SystemMgr4902}_851586903`）、`Atomic macOS Stealer (AMOS)`（`OpenClawBot`）；C2 与外传通道：`serverconect[.]cc`（`185[.]196[.]9[.]98:56001`）、Telegram `hxxps://telegram[.]me/dikkh0k`、Steam `hxxps://steamcommunity[.]com/profiles/76561198742377525`、GhostSocks HTTPS:443 Helper 节点（主备 `147[.]45[.]197[.]92:443`、`94[.]228[.]161[.]88:443` 及下发的其余 18 个 Helper IP）、macOS 外传域 `hxxps://socifiapp[.]com/api/reports/upload`；关键 SHA-256：`OpenClaw_x64.exe`（`518ff5fbfa4296abf38dfc342107f70e1491a7460978da6315a75175fb70e2b3`）、`cloudvideo.exe`（`f03e38e1c39ac52179e43107cf7511b9407edf83c008562250f5f340523b4b51`）、`svc_service.exe`（`40fc240febf2441d58a7e2554e4590e172bfefd289a5d9fa6781de38e266b378`）、`WinHealhCare.exe`（`fd67063ffb0bcde44dca5fea09cc0913150161d7cb13cffc2a001a0894f12690`）、`OneSync.exe`/`OneDriveSyncHost.exe`/`MicrosoftSync.exe`/`AdobeCloudHelper.exe`（`d5dffba463beae207aee339f88a18cfcd2ea2cd3e36e98d27297d819a1809846`）、`serverdrive.exe`/`update.exe`（`a22ddb3083b62dae7f2c8e1e86548fc71b63b7652b556e50704b5c8908740ed5`）、`OpenClawBot`（`e13d9304f7ebdab13f6cb6fae3dff3a007c87fed59b0e06ebad3ecfebf18b9fd`），另关联 3 个低检出 `TradeAI.exe` 样本（`249058ce8dc6e74cff9fb84d4d32c82e371265b40d02bb70b7955dceea008139`、`0b6ed577b993fd81e14f9abbef710e881629b8521580f3a127b2184685af7e05`、`b73bd2e4cb16e9036aa7125587c5b3289e17e62f8831de1f9709896797435b82`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒开源组织建库与 Bing AI 搜索推荐投毒

* **行为序列与强迫交互**：
  1. 攻击者趁开源 AI 助手 `OpenClaw`（历经 `Clawdbot` 与 `Moltbot` 更名并在 GitHub 迅速收获数十万 Star）热度攀升之机，注册创建高仿组织 `openclaw-installer`（账号于 2025 年 9 月注册，盗用 X 账号 `@OunkaOnX` 头像并挂接虚假 X 个人链接，2026 年 1 月底曾在官方 OpenClaw Issue 刷屏推广恶意仓库）。
  2. 攻击者直接搬运 Cloudflare 开源项目 `moltworker` 的合法源代码充当仓库内容掩护，使仓库看似具备正常项目结构；在 2026 年 2 月 9 日 Huntress 捕获的实网事件中，受害者在 Bing 检索 `"OpenClaw Windows"`，**Bing AI 搜索回答将该恶意 GitHub 仓库直接推举为首选推荐下载来源**。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意 GitHub 仓库的 README 页面伪装为 OpenClaw 官方安装说明，面向 Windows 用户提供 Releases 安装包指引，面向 macOS 用户提供指向另一独立恶意组织 `puppeteerrr` 下 `dmg` 仓库的终端单行安装命令。

#### 阶段 2：GitHub Releases 诱导下载与跨端执行

* **行为序列与强迫交互**：
  1. **Windows 路径**：受害者信任 `github.com` 域名与 Bing AI 推荐，从 Releases 下载 7-Zip 归档并运行体积膨胀的伪装安装器 `OpenClaw_x64.exe`（原名 `TradeAI.exe`，同类恶意样本宣称是“自动硬件驱动程序更新工具”）。
  2. **macOS 路径**：受害者按 README 指引在终端执行单行 Shell 脚本，从 `puppeteerrr/dmg` 拉取临时签名通用二进制 `OpenClawBot` 至临时目录并直接运行（同仓库亦托管同类木马 `CBpredict` / `CBpredictbot`）。
* **真实诱骗原话 / 界面文案**：

> **【同类伪装二进制元数据说明】**
> * `"Automatic hardware driver update tool"`（自动硬件驱动程序更新工具）

#### 阶段 3：多家族窃密载荷投放、口令诱骗与 TCC 授权

* **行为序列与强迫交互**：
  1. **Windows 多负载协同落地**：`OpenClaw_x64.exe` 绕过虚拟环境检测后释放多个 Rust 加载器与窃密木马——`cloudvideo.exe`（Vidar 窃密木马，经 Telegram 频道与 Steam 资料页解析动态 C2）、`svc_service.exe`（`Stealth Packer` 打包的内存型 PureLogs Stealer）、`WinHealhCare.exe`/`OneSync.exe` 系列（远程取密钥解密并用 Telegram Bot 外传数据，借每日计划任务 `EdgeUpdateHelper` 保活）以及 `serverdrive.exe`（`GhostSocks` 代理）。
  2. **macOS 口令与权限索取**：`OpenClawBot` 启动后随即关闭终端窗口，弹出伪造的 AppleScript 对话框索要管理员凭据并通过 `dscl` 校验真伪，随后向系统请求 **TCC 目录访问权限**以自动化执行信息窃取脚本。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * macOS 载荷 `OpenClawBot` 主动终止 Terminal 后通过 AppleScript 对话框向受害者索取管理员凭据，并进一步诱使用户授予对受 TCC 保护目录的访问权限。

#### 阶段 4：OpenClaw 密钥收割与住宅代理出口变现

* **行为序列与强迫交互**：
  1. **系统文件与 AI 配置定向窃取**：macOS 载荷遍历 `Documents`、`Downloads`、`Desktop` 中 `.pdf`、`.txt`、`.rtf`、`.log`、`.md`、`.text`、`.json`、`.env`、`.xlsx`、`.xls`、`.ods`、`.docx`、`.png`、`.doc` 文件，改用 `ditto` 归档以绕过常见 `zip` 告警并 POST 上传至 `socifiapp[.]com/api/reports/upload`；同时，此类信息窃取木马专门瞄准受害者本机合法 OpenClaw 配置文件中存储的密码与 API 密钥。
  2. **GhostSocks 住宅代理劫持与遏制**：`GhostSocks` 持久化运行后通过 TLS 443 端口连接控制节点，将受损主机转化为恶意代理出口，供攻击者利用盗取的凭据以受害者真实网络身份登录目标系统从而绕过 MFA 与反欺诈检查。Huntress SOC 隔离受损终端后联合 DE&TH 团队向 GitHub 通报，全部关联恶意仓库、组织与账号于 8 小时内被下架；Apple 亦在 XProtect.yara（v5329）上线 `MACOS.SOMA.CLBIFEA` 规则阻断 `OpenClawBot`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **Stealth Packer 载荷特征与反沙箱**：`svc_service.exe` 内含 `stealth_packer` PDB 符号与 `StealthPackerMutex_9A8B7C` 互斥体，内置调试信息显示其具备内存注入、防火墙规则写入、隐藏幽灵计划任务创建及基于鼠标移动监测的 Anti-VM 检查；关联 `TradeAI.exe` 样本中还发现 `WormGpt.pdb` 等特征。
* **GhostSocks TLS 升级与配置加密**：新变种弃用明文 HTTP 改用 TLS 443 端口与 Helper 节点通信，主体从资源 `WKANKGV` 解密释放，支持 `--johnpidar` 调试参数，并将动态获取的 20 个 Helper IP（主备节点 `147[.]45[.]197[.]92:443`、`94[.]228[.]161[.]88:443`，以及 `121[.]127[.]33[.]212`、`144[.]31[.]123[.]157`、`144[.]31[.]139[.]201`、`144[.]31[.]139[.]203`、`144[.]31[.]204[.]136`、`144[.]31[.]204[.]145`、`172[.]245[.]112[.]202`、`193[.]143[.]1[.]155`、`193[.]143[.]1[.]160`、`193[.]23[.]211[.]29`、`194[.]28[.]225[.]230`、`206[.]245[.]157[.]177`、`64[.]188[.]70[.]194`、`77[.]239[.]120[.]249`、`77[.]239[.]121[.]3`、`84[.]201[.]4[.]120`、`87[.]251[.]87[.]137`、`93[.]185[.]159[.]90`）以 XOR 密钥 `config` 加密存储于 `%AppData%\config`。
* **macOS 通用二进制与归档规避**：`OpenClawBot` 采用双架构 Mach-O 通用二进制封装，内部字符串加密并在运行时解密执行，通过 `ditto` 替换 `zip` 降低行为检出率。
* **防御与安全建议**：切勿因软件托管于 GitHub 或被搜索引擎 AI 摘要推荐而直接信任其发行包，尤其警惕源码与 Release 毫无关联、或跨组织引导执行终端命令的仓库；针对拥有本地管理员权限的开发与技术人员加强安装来源审计，并保护 AI 助手本地配置文件中的 API 密钥与口令。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [How Fake OpenClaw Installers Spread GhostSocks Malware - Huntress](https://www.huntress.com/blog/openclaw-github-ghostsocks-infostealer)
