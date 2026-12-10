# [事件] Sophos深度拆解AMOS规模化窃密链：循环索密经dscl核验落盘隐藏.pass并替换Ledger与Trezor硬件钱包应用案

* **攻击类型**：ClickFix 终端自执行诱导、循环凭据诱骗及系统级持久化信息窃密（macOS 恶意软件即服务 MaaS）
* **活跃时间与地区**：自 2023 年 4 月起持续活跃并演化至 2026 年 5 月（2026 年 5 月 14 日由 Sophos X-Ops 基于真实 MDR 客户事件发布拆解；同期含 2025 年 8 月 SHAMOS 变种及 2025 年 12 月 ChatGPT/Grok 搜索投毒分发） · 波及全球 macOS 个人与企业终端 · AMOS 占 2025 年 Sophos 全部 macOS 防护更新量的 **近 40%**（超其他任意单一 macOS 家族的两倍），并占报告发布前三个月内 macOS 窃密类客户上报案件的 **近半数**
* **涉事软件与样本**：恶意家族 Atomic macOS Stealer（AMOS，Sophos 检出名 `OSX/Infostl-FH`、`OSX/InfoStl-GA`）；社会工程诱饵涵盖 ClickFix 终端命令页、虚假软件安装器、破解应用及 AI 模型/ChatGPT/Grok 搜索投毒页面；内置伪造 `Ledger Wallet` 与 `Trezor Suite` 桌面端替换模块；涉事载荷与 C2 基础设施包括 `sphereou[.]com`（引导与二阶段更新载荷）、`38[.]244[.]158[.]56`（数据外传端点）、`45[.]94[.]47[.]204` 及 `sassonco[.]com`（注册与任务下发）；关键主机侧落盘对象涉及明文密码缓存 `/Users/<username>/.pass`、二阶段载荷 `/tmp/update`、暂存归档 `/tmp/91897/` 与 `/tmp/out.zip`、隐藏驻留组件 `.agent`/`.mainhelper` 及持久化配置 `/Library/LaunchDaemons/com.finder.helper.plist`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：ClickFix 社工引流与终端一阶段引导启动

* **行为序列与强迫交互**：
  1. 攻击者放弃漏洞利用链，转而结合虚假安装器、破解软件、AI 模型/ChatGPT/Grok 对话搜索投毒以及 ClickFix 社工页面，诱骗 macOS 用户在系统 Terminal 中主动粘贴并执行经编码隐藏的一行终端指令。
  2. 指令解码后从攻击者控制的站点（`sphereou[.]com`）下载并直接运行一阶段引导脚本，跳过浏览器下载隔离与常规安装校验。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（ClickFix 与软件诱饵）】**
> * 攻击者通过 ClickFix 风格网页、伪装软件安装程序、破解应用或 AI 工具/对话相关搜索结果，诱导受害者主动复制并在 macOS 终端中运行指定命令以启动后续引导流程。

#### 阶段 2：循环系统密码诱骗、本地目录核验与明文落盘 `.pass`

* **行为序列与强迫交互**：
  1. 一阶段脚本调用 `osascript` 渲染仿 macOS 系统样式的密码输入对话框，采用反复循环弹窗策略持续向受害者施压，直至捕获有效登录口令。
  2. 每次捕获输入后，脚本立即调用系统目录服务工具（`dscl`）在本地静默核验用户名与口令真伪；一旦验证通过，便将明文系统密码直接写入用户主目录隐藏文件 `/Users/<username>/.pass`，供后续提权与窃密模块复用。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（循环索密弹窗）】**
> * 恶意脚本持续反复弹出仿系统风格的密码输入框，要求受害者输入 macOS 系统登录密码，直至校验确认输入为真实口令后才停止提示。

#### 阶段 3：提权放行二阶段载荷、反虚拟化排查与全盘窃密及硬件钱包替换

* **行为序列与强迫交互**：
  1. 借助已验证的系统密码，脚本从 `sphereou[.]com` 拉取二阶段 Mach-O 载荷落盘至 `/tmp/update`，通过提权清除文件隔离扩展属性以绕过系统安全告警并启动执行。
  2. 二阶段载荷先借 `osascript` 查询硬件与系统信息排查 QEMU、VMware、VirtualBox、Parallels 及 KVM 等虚拟化沙箱，确认处于真实宿主环境后采集主机标识与硬件 UUID。
  3. 依据内置配置开关（`CONFIG_STEAL_FINDER`、`CONFIG_STEAL_NOTES_API`、`CONFIG_STEAL_HISTORY`），窃密器在 `/tmp/91897/` 暂存目录批量搜刮 macOS 钥匙串、Firefox 与 Chrome/Chromium 配置文件（Cookie、保存密码、表单历史、本地会话令牌及扩展/IndexedDB 存储）、Apple 备忘录媒体附件及加密钱包信息；同时内置高仿 `Ledger Wallet` 与 `Trezor Suite` 替换模块，意图进一步窃取硬件钱包凭证与助记词。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：本地归档外传、LaunchDaemon 系统级驻留与 C2 轮询控制

* **行为序列与强迫交互**：
  1. 恶意程序调用 macOS 原生归档工具（`ditto`）保留资源分叉与扩展属性，将暂存数据整体压缩为 `/tmp/out.zip`，随后直接向硬编码外部 IP（`38[.]244[.]158[.]56`）发起上传请求以规避基于域名的网络拦截。
  2. 为建立跨重启长期控制，攻击者利用先前获取的管理员口令将隐藏辅助组件（`.agent`、`.mainhelper`）注册为 root 属主的系统级守护项 `/Library/LaunchDaemons/com.finder.helper.plist`，并定期向 C2 节点（`45[.]94[.]47[.]204` 及 `sassonco[.]com`）注册心跳与拉取后续指令。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Sophos X-Ops 绘制的 AMOS 变种十阶段端侧执行链总览，呈现从终端粘贴命令、本地口令核验落盘 .pass、反沙箱采集外传到 LaunchDaemon 持久化的全流程](../../../../assets/report_screenshots/p1_perm/www-sophos-com-b80a80f4cd_935c4aa5.png)

---

### 真实样本静态逆向与代码对抗特征

* **“本地实时鉴密 + 明文持久化缓存”凭据获取模型**：与盲目回传用户输入不同，AMOS 在弹窗循环中结合 `dscl` 本地认证校验确保 100% 捕获有效口令，随即缓存至点前缀隐藏文件 `.pass`，直接打通后续清除文件隔离属性与写入系统级守护项的提权链路。
* **模块化配置驱动与加密硬件钱包应用替换**：样本通过显式配置项动态控制 Finder 文件、备忘录附件与浏览历史的搜刮范围，并集成伪造 `Ledger Wallet` 与 `Trezor Suite` 桌面伴侣应用，将单次数据窃取延伸为持续性加密资产劫持。
* **核心战术归类与端侧防御要点**：整体链条聚焦于**初始执行诱导、本地凭据窃取与系统级持久化驻留**三类核心阶段。端侧防护应重点阻断浏览器向 Terminal 的异常粘贴执行行为，落实最小权限原则（移除默认本地管理员权限）、禁止用户主目录点前缀隐藏文件执行，并对 `dscl` 核验后紧随创建隐藏文件、非标准进程访问钥匙串/备忘录及新增 root 属主 `LaunchDaemons` 实施实时告警与拦截。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Why AMOS Matters: dscl Password Validation to .pass, Fake Ledger/Trezor Apps & com.finder.helper.plist LaunchDaemon - Sophos X-Ops](https://www.sophos.com/en-us/blog/why-amos-matters-the-macos-malware-stealing-data-at-scale)
