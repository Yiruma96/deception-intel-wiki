# [APT] Flax Typhoon（Ethereal Panda）SoftEther VPN 伪装系统进程持久化

* **攻击类型**：高危权限诱导与隐蔽持久化（XSS 注入网页生成假冒登录凭据框诱导下载、利用系统内建工具拉取合法 SoftEther VPN 并重命名为系统核心进程注册服务、关闭 RDP 网络级身份验证与劫持粘滞键辅助功能、借 HTTPS 协议隧道长期驻留）
* **活跃时间与地区**：2017 年（MicroScan 平台早期启用）至 2026 年 10 月（2021 年中起活跃，微软 2023 年 8 月披露、CISA 等十国机构 2026 年 10 月 8 日发布 AA26-281A）；波及台湾地区数十家政府、教育、关键制造与 IT 组织，以及美国政府、关键制造、医疗、IT、执法、教育与宗教机构和东南亚、非洲、北美多地；原文披露 MicroScan 含逾 1,300 个渗透脚本，未公布具体经济损失金额。
* **涉事软件与样本**：
  * 威胁组织与关联实体：**Flax Typhoon**（重叠追踪名 **Ethereal Panda**、**Red Juliett**；CISA AA26-281A 指出由 Integrity Technology Group 提供工具与基础设施支撑）
  * 伪装系统进程与载荷：合法 **SoftEther VPN Bridge**（原 `vpnbridge.exe`，重命名为 **`conhost.exe`** 或 **`dllhost.exe`** 注册服务；SHA-256：`b1552703ff0035f197c22cdb3a514bb6aa45ec98de3ef5409faab0978f18c35e`、`8a592e22c51311d482272ec5aba0103c9cd0cfd78e5b5ba75dfa8f1c56926672`、`86f1cfa6a2e0a8cb6fc1fbee28472308e6467932f8658a6a4885e29ed8c34a67`）；伪装遥测进程 **`DiagTrack.exe`**（`804a53be802378a8ec4c94602fd3d6584e0d472d83148e8a42c731950fec415d`，由 XSS 诱骗下载的 **`live700_v1.exe`** 启动，`c4503db6ece93eddf4511e787607cb14606a1df9f526f1e39992497119437cec`）
  * 辅助攻击与窃密工具：WebShell（**China Chopper**、`b374.php`、`back.pl`、`error.jsp`、`file_back.aspx`、`gf.phtml`、`yaml-payload.jar`）、提权工具（**`JuicyPotato.exe`** `e7e727458f573dded05537baddac2867d2801db1c3c74410398d063dfd6f6575`、**BadPotato**）、扫描与窃密套件（**MicroScan**、**EBurst**、**Mimikatz**、**`DC.exe`** `9dc85f9569a15eaf51c7d34254767ea30dd67b2178cec4cc7125288b9544fe00`、**`b.exe`** `e93244080a749b521f63476343ce3c81cc8c1b672fa0d9e67359aee37544c784`、**`secretsdump.exe`** `644decbc6ce8c52382f4755fa6fc2cb4d89a0e7ec0e574c11b398a6f2eed04b1`、**`secretsdump.py`** `67db57a1f957031b78f29aa91e2e87780eae3835290259eff846d8f14afb794b`、**`curlc4.txt`** `8b869a5edaff74ff18bca3658a519a19771e66d00ff7849af7a142dd6fc8da85`、**`office-cli`** `add7dd142e4f7e2873bc8f7b7fb6308063608e0b49a773dea93abad4047f1489`）
  * 仿冒域名、C2 与 TLS 指纹：`javacheck.ooguy[.]com`、`javaupdate.giize[.]com`、`gate.sinica.edu.tw.checkapi[.]cf`、`careers.trendmicro.96html[.]com`、`msedge[.]store`、`www.sofeter[.]ml`、`dns.studiocloud[.]xyz`、`natcloudservice[.]com`、`upl.natcloudservice[.]com`（`149.28.132[.]137`）；SoftEther TLS SHA-1 指纹 `7992c0a816246b287d991c4ecf68f2d32e4bca18`（`vpn437972693.sednc[.]cn`）、`5437d0195c31bf7cedc9d90b8cb0074272bc55df`（`asljkdqhkhasdq.softether[.]net`）、`cc1f0cdc131dfafd43f60ff0e6a6089cd03e92f1`（`vpn472462384.softether[.]net`）、`2c95b971aa47dc4d94a3c52db74a3de11d9ba658`（`softether`）
  * 高危权限与篡改点：本地 `SYSTEM` 提权、关闭 RDP 网络级身份验证（NLA）、劫持辅助功能粘滞键（`sethc.exe`）、注册自启动系统服务、LSASS/SAM 转储与域控 DCSync 访问

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：边界漏洞扫描、WebShell 植入与 XSS 钓鱼弹窗诱骗

* **行为序列与强迫交互**：
  1. 攻击者使用开源扫描器与 **MicroScan** 扫描公网暴露面并利用已知漏洞在目标服务器植入 **China Chopper** 等 WebShell 获取执行权限。
  2. 针对网页访客，攻击者利用第三方站点的 XSS 漏洞注入恶意脚本，**在正常网页上动态渲染出“用户名/密码”登录框诱骗填写凭据**；用户提交后，页面即生成受密码保护的 `.zip` 下载链接（内含 `live700_v1.exe`）。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * XSS 载荷在受感染网页执行后，会篡改界面内容以显示用户名和密码输入框诱骗用户提交凭据；用户提交任意账号密码后，页面即生成加密 `.zip` 文件下载链接（内含启动伪装系统进程 `DiagTrack.exe` 的 `live700_v1.exe`）（CISA AA26-281A 原文："this payload modifies webpage content to display username and password fields, facilitating user credential harvesting... After a user enters any username and password, the executed XSS payload page generates a link to download a password-protected .zip file."）。

#### 阶段 2：本地提权与系统工具（LOLBins）拉取伪装软件

* **行为序列与强迫交互**：
  1. 权限受限时，攻击者投放 `JuicyPotato.exe` 或 `BadPotato` 提升至 `SYSTEM` 权限。
  2. 随后调用系统自带下载工具（PowerShell、`certutil`、`bitsadmin` 或 Linux 下的 `curl`/`wget`）从 `javacheck.ooguy[.]com`、`javaupdate.giize[.]com` 等伪装域名拉取合法 **SoftEther VPN** 可执行文件。
* **真实诱骗原话 / 界面文案**：

> **【文件与域名伪装标识】**
> * 进程伪装名：`"conhost.exe"`、`"dllhost.exe"`、`"DiagTrack.exe"`
> * 仿冒合法更新与机构域名：`javacheck.ooguy[.]com`、`javaupdate.giize[.]com`、`upgrate.checkapi[.]cf`、`msedge[.]store`、`www.sofeter[.]ml`、`gate.sinica.edu.tw.checkapi[.]cf`、`careers.trendmicro.96html[.]com`

#### 阶段 3：辅助功能劫持、进程伪装与服务持久化

* **行为序列与强迫交互**：
  1. 攻击者修改注册表关闭 RDP NLA 验证，并将辅助功能粘滞键（`sethc.exe`）调试器劫持为任务管理器，从而在登录界面绕过认证直接获取高权限交互终端。
  2. 将 SoftEther VPN Bridge（`vpnbridge.exe`）重命名为 **`conhost.exe`** 或 **`dllhost.exe`** 并注册为开机自启动服务，借合法软件签名与系统进程名规避端侧安全软件拦截。

![阶段 3 实景（报告原图）：微软披露的 Flax Typhoon 从初始访问、权限提升、NLA 禁用与粘滞键劫持至 SoftEther VPN-over-HTTPS 远控的完整攻击链示意图](../../assets/report_screenshots/p1_perm/www-microsoft-com-ba76a17fab_ababf5fa.png)

* **真实诱骗原话 / 界面文案**：原文未披露本阶段针对终端用户的额外弹窗话术。

#### 阶段 4：HTTPS 隧道长控、凭据收割与邮件窃密

* **行为序列与强迫交互**：
  1. 启用 SoftEther **VPN-over-HTTPS** 模式，将内网穿透流量封装于 443 端口 HTTPS 信道中维持隐蔽长控。
  2. 依托隧道开展内网扫描、枚举系统还原点，并使用 **Mimikatz**、`secretsdump` 与 **`DC.exe`** 转储系统及域控凭据；同时利用 **EBurst**、PHP 机器人 **`Curlc4.txt`** 与 **`office-cli`** 经微软 EWS/Office 365 接口持续窃取邮件，将数据伪装为 `.gif`/`.png`/`.js` 文件加密回传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段针对受害者的诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **进程伪装与防御检测机制**：
  * SoftEther 载荷原始 PE 版本信息仍保留 `vpnbridge.exe` 或 `SoftEther VPN`，但磁盘与命令行名被篡改为系统目录外运行的 `conhost.exe` 或 `dllhost.exe`；结合父进程关联（如数据库或脚本下载器派生外连进程）是端侧核心检测依据。
* **窃密机器人与域控组件架构特征**：
  * **`Curlc4.txt`**：立式 PHP 邮箱采集器，遍历系统可写路径暂存数据并把子进程名改写为 `crypto`，经 RC4 或 AES-128-CBC 加密压缩后通过带 `X-Id` 标识头的 HTTPS 请求回传至 `natcloudservice[.]com/ews`。
  * **`office-cli`**：读取包含 `client_id`、`tenant_id` 与 `secret` 的 JSON 配置，通过标准授权接口自动归档云端邮箱数据并供自建 Web 端按 URL 参数检索。
  * **`DC.exe` 与 `live700_v1.exe`**：`DC.exe` 绑定域控 RPC 复制服务检索 AD 账号与信任属性；`live700_v1.exe` 启动伪装进程 `DiagTrack.exe` 与 `dns.studiocloud[.]xyz` 建立加密 HTTP 通信并内置邮箱查询功能。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Flax Typhoon using legitimate software to quietly access Taiwanese organizations - Microsoft](https://www.microsoft.com/en-us/security/blog/2023/08/24/flax-typhoon-using-legitimate-software-to-quietly-access-taiwanese-organizations)
  * [Chinese Government-linked Cyber Threat Actors Combine Automated and Hands-on Hacking Tools - CISA AA26-281A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-281a)
