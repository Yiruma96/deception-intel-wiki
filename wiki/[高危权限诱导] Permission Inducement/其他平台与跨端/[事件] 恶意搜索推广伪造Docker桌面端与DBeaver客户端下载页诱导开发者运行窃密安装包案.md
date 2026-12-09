# [事件] 恶意搜索推广伪造Docker桌面端与DBeaver客户端下载页诱导开发者运行窃密安装包案

* **攻击类型**：恶意搜索广告与可信平台滥用（Malvertising / Trusted Platform Abuse）· 伪造开发运维与 AI 客户端下载入口投递远程控制与窃密木马（高危权限诱导 / 初始访问与凭据窃取）
* **活跃时间与地区**：2025 年 5 月起持续活跃；Cisco Talos 于 2026 年 7 月披露 UAT-11795 行动（自 2025 年 6 月起，主要波及美国，少量涉及德国、罗马尼亚与委内瑞拉）；Huntress 于 2026 年 7 月披露 FakeAgent 行动（2026 年 4 月曾利用 Docker Hub 分发伪造 Docker Desktop 安装包，7 月 21–22 日两日内波及 29 家机构，恶意页面移除前浏览量达 7,100 次）。
* **涉事软件与样本**：伪装软件涵盖 DBeaver Community Edition（`dbeaver-ce-windows-x86_64.exe`）、Docker Desktop（`DockerDesktop.exe`）、Claude Desktop（`ClaudeDesktop.exe`）、MobaXterm（`MobaXterm_v26.1.exe`）、Cisco WebEx/Zoom 及 FACEIT；滥用可信平台包括 Claude Public Artifacts（`claude[.]ai`）与 Docker Hub，代表性外跳及载荷托管域名包括 `download-app[.]us`、`web-devtools[.]com`、`zynaris[.]io` 等；恶意家族包括 Starland RAT、WLDR C2 内存植入体、CastleStealer、Remcos RAT 及 SectopRAT；伴随滥用合法签名宿主程序（JetBrains `jcef_helper.exe`、IBM SPSS `sslconf.exe`）侧加载恶意动态库（`libcef.dll`、`tempdir.dll`）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：面向开发者与办公用户的恶意广告及可信平台引流

* **行为序列与强迫交互**：
  1. **案例 A（FakeAgent / Docker 与 Claude 桌面端仿冒波次）**：2026 年 4 月攻击者滥用 Docker Hub 分发伪造 Docker Desktop 安装程序；7 月则在 Bing 投放针对 `"CLAUDE DESKTOP APP"` 检索词的恶意赞助广告，将用户直接引流至托管在官方域名 `claude[.]ai` 下的公开用户生成页面（Public Artifact），借助官方主域信誉消除开发者与企业员工戒心。
  2. **案例 B（UAT-11795 / DBeaver 与运维工具仿冒波次）**：自 2025 年 6 月起，攻击者围绕数据库客户端（DBeaver）、SSH 终端（MobaXterm）及会议软件投放仿冒下载站点，并结合 ClickFix 社会工程诱导目标触发初始下载器。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * Bing 赞助搜索结果将页面伪装为官方 Claude Desktop 应用与 Cowork 下载入口，页面托管于 `claude[.]ai` 公开组件路径下，点击 `"Download"`（下载）按钮后静默跳转至外部仿冒下载站；同类手法亦在 Docker Hub 上伪装为合法 Docker Desktop 安装入口。

![阶段 1 实景（报告原图）：Cisco Talos 监测到的 UAT-11795 行动受害地域分布图（主要集中于美国，零星波及德国、罗马尼亚及委内瑞拉）](../../assets/report_screenshots/p1_perm/blog-talosintelligence-c-aa0c74c30b_3f3b5e6c.png)

#### 阶段 2：多跳重定向下发木马化安装包或侧加载载荷

* **行为序列与强迫交互**：
  1. **FakeAgent 链路**：用户点击伪装下载页按钮后，经外部中转域名（`claude.ai.download-app[.]us` 等）跳转下载伪造的 `ClaudeDesktop.exe` 安装包，其本质为经重命名的合法 JetBrains 组件并捆绑篡改后的 `libcef.dll`。
  2. **UAT-11795 链路**：受害者执行远程 HTA 下载器或直接获取基于 NSIS 打包的木马化安装包（如伪造 DBeaver、MobaXterm 安装程序），包内封装独立 Python 运行时及伪装为许可协议文本的恶意编译加载器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：终端提权交互、DLL 侧加载与持久化驻留

* **行为序列与强迫交互**：
  1. **FakeAgent 链路**：受害者运行伪装安装包后，合法签名宿主进程自动侧加载同目录恶意 `libcef.dll`，并在本机写入同名持久化副本（`DockerDesktop.exe`）与计划任务，同时添加 Defender 排除项及部署第二阶段合法签名程序（IBM SPSS `sslconf.exe` 侧加载 `tempdir.dll`）。
  2. **UAT-11795 链路**：NSIS 安装脚本静默调起内置 Python 运行时解密并在内存中加载 Starland RAT；若当前权限受限，木马尝试触发系统 UAC 提权请求以注册高权限登录计划任务，并辅以启动目录快捷方式与自启动注册表项确保持久化。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：链上弹性通联、敏感凭据窃密与多阶段载荷投递

* **行为序列与强迫交互**：
  1. **FakeAgent 链路**：恶意组件通过以太坊/BSC 智能合约动态获取加密 C2 地址（EtherHiding），解密释放 .NET 远控木马 SectopRAT，窃取受害主机浏览器保存的密码、Cookie、信用卡与自动填充信息及即时通讯凭据，并支持隐藏虚拟桌面（HVNC）远程操控。
  2. **UAT-11795 链路**：Starland RAT 采集宿主机硬件标识、域环境信息、桌面截屏及 40 余种加密货币桌面端/扩展钱包清单，经加密回传至 C2 并向攻击者 Telegram 机器人推送感染通知；主 C2 不可达时改由 Polygon 智能合约解析备用域名，并按指令进一步投递 CastleStealer、Remcos RAT 或纯内存 PowerShell 框架 WLDR C2 代理。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Cisco Umbrella 记录的 UAT-11795 核心分发与 C2 恶意域名解析活跃趋势统计](../../assets/report_screenshots/p1_perm/blog-talosintelligence-c-aa0c74c30b_ed6fc13b.png)

---

### 真实样本静态逆向与代码对抗特征

* **多重白加黑侧加载与 GPU 反分析屏障**：FakeAgent 连续利用 JetBrains 与 IBM SPSS 的有效签名二进制文件实施 DLL 侧加载；一阶段动态库采用 VMProtect 强混淆，二阶段 `tempdir.dll` 通过 DirectX 图形接口检测虚拟化显卡特征、低显存及着色器计时规避沙箱，并将加密载荷（`appcfg.dat`）交由定制 DirectX SM5 计算着色器完成非标准 AES-256-CTR 解密，绕过传统 CPU 加密接口监控。
* **模块化内存执行与安全机制规避**：UAT-11795 将编译后的 Python 加载器伪装为 `LICENSE.txt` 混入 NSIS 安装包，在内存中释放 Starland RAT 并基于硬件标识（HWID）绑定加密信封；其配套 Shellcode 加载器通过运行时哈希解析系统 API，在内存中压制 AMSI 与 ETW 检测接口，进而采用反射注入或 .NET CLR 加载窃密载荷；定制 WLDR 代理基于 PowerShell 并发 `RunspacePool` 实现加密流式指令回显。
* **区块链弹性基础设施（EtherHiding）**：两条攻击链均借助公链智能合约（Polygon / Ethereum BSC）存储加密 C2 配置，提升恶意基础设施的抗封堵与动态轮换能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Cisco Talos - UAT-11795 deploys novel Starland RAT and bespoke WLDR C2 implant](https://blog.talosintelligence.com/uat-11795-deploys-novel-starland-rat-and-bespoke-wldr-c2-implant-in-financially-motivated-campaign)
  * [Huntress - Inside FakeAgent Malvertising Campaign](https://www.huntress.com/blog/fakeagent-claude-desktop-malvertising-ends-in-dotnet-rat)
