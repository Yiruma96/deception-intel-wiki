# [事件] SecTopRAT（ArechClient2）借 ClickFix 假 Cloudflare 验证码与 GHOSTPULSE 加载链投递窃密事件

* **攻击类型**：ClickFix 假冒 Cloudflare 抗 DDoS 验证码剪贴板劫持（Pastejacking） / DLL 侧加载与 PNG IDAT 载荷解密（GHOSTPULSE）投递远程访问木马与信息窃密木马
* **活跃时间与地区**：2024 年 3 月 ClickFix 手法初现并持续扩散至 2025 年，本次针对性活动由 Elastic Security Labs 于 2025 年 6 月 18 日披露（基础设施追踪覆盖此前 7 个月，C2 节点活跃至 2025 年 6 月中旬） · 面向全球终端用户与企业环境（Elastic 遥测显示 2025 年第一季度 ClickFix 告警量较上一季度显著上升；通过服务端指纹聚合关联出过去 7 个月内跨多个自治系统的 120 台独立 C2 服务器，其中 19 台此前已被安全厂商标记为 SectopRAT / ARECHCLIENT2，2025 年 6 月 1 日后新出现的 13 个节点在 VirusTotal 均被标记为 SectopRAT C2，刊文时仍有 37 个活跃 C2 节点）
* **涉事软件与样本**：
  * **最终载荷**：`ARECHCLIENT2`（又名 `SECTOPRAT`，2019 年 11 月首次发现的 .NET 远程访问与信息窃密木马，SHA-256：`4dc5ba5014628ad0c85f6e8903de4dd3b49fed65796978988df8c128ba7e7de9`）
  * **多阶段加载器**：`GHOSTPULSE`（又名 `HIJACKLOADER`、`IDATLOADER`）及中间层原生 x86 `.NET` 加载器（SHA-256：`f92b491d63bb77ed3b4c7741c8c15bdb7c44409f1f850c08dce170f5c8712d55`）
  * **载荷压缩包与组件**：`ComponentStyle.zip`（内含合法宿主程序 `Crysta_x86.exe` / `Crysta_X64.exe`、恶意侧加载 DLL `DllXDownloadManager.dll` / IoC 记作 `DivXDownloadManager.dll`，SHA-256：`2ec47cbe6d03e6bdcccc63c936d1c8310c261755ae5485295fecac4836d7e56a`、含 IDAT 加密载荷的 PNG 文件 `Heeschamjet.rc` / `Heeschamjiet.rc`，SHA-256：`a8ba1e14249cdd9d806ef2d56bedd5fb09de920b6f78082d1af3634f4c136b90`、加密配置结构文件 `Shonomteak.bxi`）
  * **被入侵广告代理商子域名与钓鱼页 IP**：`clients[.]dealeronlinemarketing[.]com/captcha/`、`clients[.]contology[.]com/captcha/`（及 `/Client` 路径，均解析至 `50.57.243[.]90`）
  * **外联与载荷分发节点**：感染计数域 `koonenmagaziner[.]click`、短链分发 `shorter[.]me` / `bitly[.]cx`、主 C2 `144.172.97[.]2`、备用 C2 配置页 `pastebin[.]com/raw/Wg8DHh2x`（指向 `143.110.230[.]167`，C2 端口 `9000`，关联横幅指纹 `HOST-BANNER_0_HASH: 82cddf3a9bff315d8fc708e5f5f85f20`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：利用被入侵数字广告代理商子域展示假冒 Cloudflare 抗 DDoS 验证码

* **行为序列与强迫交互**：
  1. 攻击者入侵一家长期运营的数字广告代理商的客户端服务器（`50.57.243[.]90`），复用其原本用于托管广告表单与 PDF 的合法子域名（`clients[.]dealeronlinemarketing[.]com` 与 `clients[.]contology[.]com`），在 `/captcha/` 与 `/Client` 路径下部署仿冒 Cloudflare 抗 DDoS（anti-DDoS）人机校验的钓鱼页面。
  2. 页面通过高度混淆的 JavaScript 动态生成前端 HTML 结构与 `"Verify you are human"` 复选框，利用用户对常见人机校验的“验证疲劳（verification fatigue）”降低防备。
* **真实诱骗原话 / 界面文案**：

> **【假 Cloudflare 抗 DDoS 人机校验控件原话】**
> * `"Verify you are human"`（验证您是人类）

#### 阶段 2：勾选触发公网 IP 上报并将 Base64 混淆 PowerShell 写入剪贴板

* **行为序列与强迫交互**：
  1. 当受害者点击勾选 `"Verify you are human"` 复选框时，页面内嵌的混淆 JavaScript 触发两个核心函数：`runClickedCheckboxEffects` 首先请求 `https[:]//api.ipify[.]org?format=json` 获取受害主机公网 IP，并将 IP 发送至 `https[:]//koonenmagaziner[.]click/counter/<IP_address>` 完成感染计数。
  2. 随后，第二个 JavaScript 函数将一段经过 Base64 编码的 PowerShell 下载执行指令静默复制到受害者系统剪贴板，同时页面弹出看似无害的“修复/验证操作指引”，诱导用户打开 Windows「运行」对话框并粘贴执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段「运行」框指引弹窗的逐字提示语，仅披露复选框原文 `"Verify you are human"` 及诱导用户将所谓的“修复（fix）”命令粘贴至系统运行框执行。

#### 阶段 3：PowerShell 拉取 ZIP 压缩包与 GHOSTPULSE DLL 侧加载解密

* **行为序列与强迫交互**：
  1. 受害者按页面提示在 Windows「运行」对话框粘贴并执行剪贴板中的命令后，Base64 解码后的 PowerShell 逻辑从短链服务拉取下一阶段脚本，继而下载 `ComponentStyle.zip` 至 `%TEMP%` 目录并解压，随后执行其中的合法可执行程序 `Crysta_x86.exe`（报告亦提及 `Crysta_X64.exe`）。
  2. 合法宿主程序通过 DLL 侧加载（DLL Sideloading）加载同目录下的恶意 `DllXDownloadManager.dll`（GHOSTPULSE 第一阶段）。加载器对加密文件 `Shonomteak.bxi` 进行 DWORD 加法解密，提取第二阶段代码与配置（含 DLL/API 哈希、进程黑名单哈希及 `b_detect_process` 开关），将第二阶段注入通过 `LibraryLoadA` 加载的 `vssapi.dll` 中。
  3. 第二阶段首先检查目标进程列表（若 `b_detect_process` 为真且检出目标进程则延迟 5 秒执行），随后从伪装资源文件 `Heeschamjet.rc` 的 PNG `IDAT` 区块中读取并解密原生 x86 `.NET` 加载器，在新建进程中执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：AMSI 绕过、反射加载 SecTopRAT 与全量凭据窃密及远控

* **行为序列与强迫交互**：
  1. 原生 `.NET` 加载器进入目标进程后依次完成三步操作：通过挂钩 `LoadLibraryExW` 等待 `amsi.dll` 加载并进一步挂钩 `AmsiScanBuffer` 绕过 AMSI 检测；解析自身 PE 头定位 `.tls` 节区，以节区前 `0x40` 字节作为密钥异或解密 `ARECHCLIENT2` 载荷；通过 `CLRCreateInstance` 初始化 .NET 公共语言运行时（CLR）并将 `ARECHCLIENT2` 反射加载至内存。
  2. `ARECHCLIENT2`（`SECTOPRAT`）运行后采集操作系统版本、硬件信息、IP 地址、机器名与地理位置（城市、国家、时区），并针对加密货币钱包、浏览器保存密码、Cookie、自动填充数据以及 FTP、VPN、Telegram、Discord、Steam 凭据实施全量窃取。
  3. 同时，木马连接主 C2 `144.172.97[.]2`（二进制内加密硬编码）或从硬编码的 Pastebin 页面获取备用 C2 `143.110.230[.]167`，经由 Ubuntu Nginx 反向代理后的 9000 端口接收指令，授予攻击者持久化的远程控制能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **网页端两段式混淆与诱骗脚本**：前端通过高度混淆的 JS 动态渲染 DOM，点击复选框后由 `runClickedCheckboxEffects` 采集公网 IP 上报，并向剪贴板写入 Base64 编码的 PowerShell 单行拉取指令，引导终端用户通过系统「运行」对话框手动触发初始感染。
* **GHOSTPULSE 外置加密配置与 IDAT 载体**：区别于早期硬编码配置的 GHOSTPULSE 样本，本案将 Windows API 哈希、待扫描进程哈希与 `IDAT` 定位标签外置加密存储于 `Shonomteak.bxi`（DWORD 加法解密），主加密载荷封装于伪装扩展名的 PNG 图像 `Heeschamjet.rc` 的 `IDAT` 区块中，借助合法二进制 `Crysta_x86.exe` 侧加载实现免杀落地。
* **原生 `.NET` 加载器调试残留与内存解密**：中间层 `.NET` 加载器保留了基于 `MessageBoxA` 的错误调试弹窗（`F1` 对应 `LoadLibraryExW` 挂钩失败、`F2` 对应 AMSI 绕过失败、`D1` 对应未找到 `.tls` 节区、`W2` 对应 CLR 加载失败）；载荷解密采用 `.tls` 节区前 `0x40` 字节为异或密钥，最终反射加载含 `StealerSettingConfigParce` 与 `ScanResult` 等混淆类的 `ARECHCLIENT2` 程序集。
* **防溯源反向代理 C2 架构**：Elastic 结合 Censys 与 Validin 数据发现，该批 C2 服务器外层表现为运行 Canonical Linux、Nginx HTTP（8080）与 SSH（22）的 disposable 前端节点，而 9000 端口响应 Windows 服务器特征头，表明攻击者采用 Linux 反向代理隐藏真实 Windows C2 后端并高频轮换基础设施。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Elastic Security Labs: SecTopRAT (ArechClient2) Analysis](https://www.elastic.co/security-labs/threat-command/a-wretch-client)
