# [事件] Broadcom赛门铁克发布ClickLock macOS木马防护通告（2026-07）：WordPress ClickFix、GSocket后门与钥匙串窃取链

* **攻击类型**：ClickFix 欺骗指令执行诱导（零漏洞、零管理员特权依赖）/ macOS 模块化信息窃取木马与隐蔽后门植入
* **活跃时间与地区**：2026 年 5 月起活跃（Broadcom 于 2026 年 7 月 20 日援引 Group-IB 研究发布防护通告；代码分析显示该木马仍处于持续活跃开发中） · 覆盖全球 **33 个国家与地区**（超半数受感染系统位于欧洲） · 定量指标：自 2026 年 5 月以来已成功感染 **超过 100 名受害者**
* **涉事软件与样本**：
  * **恶意家族**：**ClickLock Stealer**（模块化 Shell 脚本窃密木马）及魔改版开源 **GSocket**（Global Socket）后门
  * **投递载体与 C2 基础设施**：被入侵的 WordPress 网站（托管欺骗性 ClickFix 提示弹窗）；利用 **Telegram** 作为 C2 基础设施
  * **窃取目标与高敏对象**：Web 浏览器凭据、加密货币浏览器扩展、密码管理器、桌面钱包、macOS Keychain（钥匙串）文件及 Shell 命令历史记录
  * **安全厂商检出特征（Symantec / Carbon Black）**：自适应检出 `ACM.Icacls-Lnch!g1`；文件级检出 `Trojan Horse`；Carbon Black 策略拦截已知/可疑/PUP 载荷并结合云端信誉延迟扫描；WebPulse 覆盖已观测域名与 IP

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：被入侵 WordPress 站点托管 ClickFix 诱导弹窗

* **行为序列与强迫交互**：
  1. 攻击者入侵大量合法 WordPress 网站，并在站点页面中植入欺骗性的 **ClickFix** 交互提示。
  2. 当 macOS 访客访问这些被入侵站点时，欺骗性提示弹窗诱导用户按指示复制并主动在系统终端运行恶意命令，从而实现“无需系统漏洞、无需前置管理员权限”的初始代码执行。
* **真实诱骗原话 / 界面文案**：原文未披露被入侵 WordPress 站点上 ClickFix 提示弹窗的具体英文/多语种文本。

#### 阶段 2：无特权模块化 Shell 脚本拉取与 Telegram C2 建联

* **行为序列与强迫交互**：
  1. 受害者主动触发执行后，基于模块化 Shell 脚本构建的 ClickLock Stealer 在普通用户权限下展开运行，完全规避对本地提权漏洞的依赖。
  2. 脚本建立与 **Telegram** C2 基础设施的通信通道，按模块顺序准备执行数据搜刮与持久化任务。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：浏览器/加密钱包/Keychain 与 Shell 历史全量收割

* **行为序列与强迫交互**：
  1. 模块化窃密脚本全面扫描并收集浏览器内存储的登录凭据、加密货币浏览器扩展数据、密码管理器数据及桌面钱包资产信息。
  2. 同时读取并窃取 macOS **Keychain**（钥匙串）文件以及用户的 **Shell 命令历史记录**（shell history），并将所获敏感数据通过 Telegram C2 通道外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：植入魔改版开源 GSocket 持久化后门

* **行为序列与强迫交互**：
  1. 在完成凭据与钥匙串文件收割的同时，ClickLock Stealer 还会向受害者的 macOS 设备植入一款经过修改的开源 **GSocket** 后门程序。
  2. 借助改造后的 GSocket 工具，攻击者得以在目标终端维持隐蔽且可持续的远程访问通道，为后续二次入侵或持续监控留存入口。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ClickLock Stealer malware - Broadcom Symantec Protection Bulletin](https://www.broadcom.com/support/security-center/protection-bulletin/clicklock-stealer-malware)
