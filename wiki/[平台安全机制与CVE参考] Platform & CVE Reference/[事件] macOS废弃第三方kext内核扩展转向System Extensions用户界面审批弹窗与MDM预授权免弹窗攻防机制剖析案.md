# [事件] macOS废弃第三方kext内核扩展转向System Extensions用户界面审批弹窗与MDM预授权免弹窗攻防机制剖析案

* **攻击类型**：高危系统扩展权限诱导与策略滥用 · `System Extensions` 交互审批引导及 MDM 静默预授权机制
* **活跃时间与地区**：自 macOS 10.14（引入完全磁盘访问 FDA）、macOS 10.15（强制用户审批新第三方 `kext`）与 macOS Big Sur 11.0（停用传统第三方 `kext` 加载）延续至今 · 全球 macOS 个人与企业受管终端
* **涉事软件与样本**：macOS 内核扩展机制（`kext`）、用户态系统扩展框架（`Endpoint Security`、`Network Extension`）、完全磁盘访问（Full Disk Access, FDA）及 MDM 描述文件策略体系；Trend Micro 官方技术文档以企业端侧安全代理 Server & Workload Protection for macOS（开发者 Team ID `E8P47U2H32`）为例，说明了合法 MDM 零弹窗预授权架构

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：第三方内核扩展受限与权限载体向用户态迁移

* **行为序列与强迫交互**：
  1. 自 macOS 10.15 起系统要求加载新第三方内核扩展前必须获得用户手动批准，自 macOS Big Sur 11.0 起系统不再加载传统第三方内核扩展，全面转向用户态 `System Extensions`（含端点安全与网络扩展）。
  2. 在默认开启 SIP（系统完整性保护）的现代 Mac 终端上，攻击者难以再静默载入未获特权签名的内核级组件，转而将持久化与底层监控/流量控制能力迁移至伪装为安全工具或网络软件的系统扩展及高危隐私权限申请。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱导话术（信源文档侧重系统权限边界演进与企业管理配置机制）。

#### 阶段 2：个人终端界面审批阻断与交互引导面

* **行为序列与强迫交互**：
  1. 在缺乏 MDM 预授权的终端上，首次激活第三方系统扩展或访问受保护数据区域（如邮件、消息、Safari 与 TimeMachine 数据）时，系统默认阻断并要求终端用户前往系统设置完成人工审批与权限勾选。
  2. 攻击者常利用该交互门槛，通过伪装功能说明或引导界面促使受害者误以为属于正常安装步骤，进而手动批准恶意扩展与完全磁盘访问权限。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱导原话。

#### 阶段 3：MDM 描述文件预授权与零弹窗压制机制

* **行为序列与强迫交互**：
  1. 在企业受管环境中，管理员可通过 MDM 下发系统扩展策略、网络内容过滤策略及完全磁盘访问授权配置，使端侧安全代理在首次安装后无需用户任何操作、且不弹出权限提示框即可自动生效；可选策略还可自动推送 Chrome/Firefox 浏览器扩展（Safari 受平台限制无法经 MDM 静默安装）。
  2. 该机制具备显著攻防双面性：一旦企业 MDM 管道遭入侵或受害者被诱导安装恶意配置描述文件，攻击者即可借相同机制压制端侧全部安全审批弹窗，实现静默特权落地。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱导原话。

#### 阶段 4：跨重启底层网络过滤与系统事件监控特权驻留

* **行为序列与强迫交互**：
  1. 系统扩展与完全磁盘访问权限经由用户手动放行或 MDM 预批生效后，目标组件即可在用户态持续运行。
  2. 借由 `Endpoint Security` 与 `Network Extension` 接口，授权组件能够观测进程执行、文件系统挂载等底层活动，并在网络协议栈内执行流量审查与拦截，同时获得受保护用户目录的广泛读取能力。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱导原话。

---

### 真实样本静态逆向与代码对抗特征

* **权限演进与双面配置机制**：
  * **用户态替代框架**：macOS 弃用第三方 `kext` 后，以 `Endpoint Security`（系统事件监控）与 `Network Extension`（套接字及网络内容过滤）承接高特权扩展能力，并辅以完全磁盘访问（FDA）隔离高敏用户数据。
  * **MDM 策略控制面**：合法企业部署依赖内核/系统扩展策略与网络过滤策略描述文件，通过绑定开发者 Team ID 与应用代码签名要求实现免弹窗信任下发。
* **防御与治理要点**：严格保护企业 MDM 管理通道及描述文件签名信任链，避免未经授权的配置静默下发；在端侧持续审计已批准的系统扩展 Team ID、网络内容过滤器与 FDA 白名单，及时拦截未知签名实体的扩展激活请求。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [macOS Kernel Extension (kext) Deprecation, AuxKC SIP Verification & Legacy/System Extension Persistence Mechanics - Trellix ARC](https://www.trellix.com/ja/advanced-research-center/insights-preview)
  * [Configuring macOS MDM Profiles to Suppress System/Kernel Extension User Approval Pop-ups - Trend Micro](https://docs.trendmicro.com/en-us/documentation/article/trend-vision-one-configure-mdm-macos-agent)
