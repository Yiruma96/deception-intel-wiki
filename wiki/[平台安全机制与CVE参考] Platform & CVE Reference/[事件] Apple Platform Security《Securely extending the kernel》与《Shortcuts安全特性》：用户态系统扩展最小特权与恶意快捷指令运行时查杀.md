# [事件] Apple Platform Security《Securely extending the kernel》与《Shortcuts安全特性》：用户态系统扩展最小特权与恶意快捷指令运行时查杀

* **攻击类型**：高危权限诱导 / macOS 系统扩展（`System Extensions`）最小特权边界、遗留内核扩展（`Kext`）降级风险与恶意 `Shortcuts`（快捷指令）运行时脚本诱骗分析（结合 Apple 官方两份安全规范，拆解从全权 `Kext` 向用户态三大框架演进及外部未审核快捷指令动态查杀与网页 JS 逐域授权机制）
* **活跃时间与地区**：涵盖 `macOS 10.15` 及 `macOS 11` 起系统扩展与 `Shortcuts` 安全架构演进周期 · 全球范围（原文为 Apple 官方平台安全文档，未披露单一案件发案数或涉案金额）
* **涉事软件与样本**：对照基准为 macOS 系统扩展与快捷指令双重安全架构（其一，《Securely extending the kernel in macOS》确立自 `macOS 11` 起不再推荐使用拥有全内核特权的第三方 `Kext`，全面转向运行在用户态的 `System Extensions`，包含 `DriverKit`、`EndpointSecurity` 与 `NetworkExtension` 三大框架，支持通过 `MDM` 预审批或由用户显式审批；若必须启用遗留 `Kext`，无法动态按需加载，须合并至启动时载入的辅助内核集 `AuxKC`，在 `Apple silicon` Mac 上还必须进入 `1TR` 恢复环境将启动策略设为“降低安全性 `Reduced Security`”并由内核管理守护进程 `kmd` 验证、`SIP` 强制验签及安全隔区签名写入 `Image4`；其二，《Secure features in the Shortcuts app》规范快捷指令本地加密存储与 iCloud 同步，对互联网下载的外部快捷指令弹出“未经 Apple 审查”警示并支持动作预览，持续下载更新恶意软件定义用于运行时查杀，且对 `Run JavaScript on Webpage` 动作在端侧校验恶意定义并逐个快捷指令、逐个域名弹出敏感数据访问确认，另有 `Allow Once` / `Always Allow` / `Don't Allow` 细粒度隐私授权）；对抗对象为伪装加速/去水印工具的恶意 `Shortcuts` 链接及诱导激活高危 `NetworkExtension` 或降级加载 `Kext` 的恶意程序（原文未披露具体恶意样本包名或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借实用脚本或网络加速名义投递外部快捷指令与扩展安装请求

* **行为序列与强迫交互**：
  1. 为规避传统独立二进制可执行文件容易触发拦截与用户警觉的问题，部分攻击者转而利用跨平台自动化生态或系统扩展接口，在社交平台、网盘或钓鱼网页以“一键领券”“自动去水印”“视频解析”等名义向用户投递外部 `Shortcuts`（快捷指令）分享链接；另一类伪装为“高速网络加速工具”“安全防护插件”的恶意软件，则将自己包装为必须启用系统底层网络或监控能力的桌面应用。
  2. 受害者在点击外部快捷指令链接或安装宿主应用后，即进入系统内置的外部来源核查与权限审批环节。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：触发系统“未经 Apple 审查”警示与用户态系统扩展隔离防线

* **行为序列与强迫交互**：
  1. 根据 Apple《Secure features in the Shortcuts app》，从互联网下载的外部快捷指令在添加前，系统会主动向用户发出**“未经 Apple 审查”警告**，并允许用户展开查看和审查该快捷指令包含的全部内部动作；同时，系统会定期下载更新的恶意软件定义，以便在运行时直接识别并阻断已知恶意快捷指令及其嵌入的恶意 `Safari` 网页 JavaScript 脚本。
  2. 在系统扩展层面，依据 Apple《Securely extending the kernel in macOS》，自 `macOS 11` 起 Apple 已明确不推荐使用威胁系统完整性的传统内核扩展（`Kext`），转而要求开发者在**用户态（user space）**使用 `DriverKit`、`EndpointSecurity` 与 `NetworkExtension` 框架构建功能隔离的 `System Extensions`——即便扩展自身崩溃也不会拖垮系统内核，且除企业 `MDM` 预审批外必须征得用户显式批准。若恶意程序企图强行启用传统 `Kext`，更无法动态按需注入，在搭载 `Apple silicon` 的 Mac 上还必须引导用户重启进入恢复环境（`1TR`）将安全启动策略人为降级为“降低安全性”（`Reduced Security`）并勾选启用内核扩展，由 `kmd` 合并至辅助内核集 `AuxKC` 并经安全隔区签名纳入启动 `Image4` 评估。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：话术掩护与动作嵌套诱导用户放行高危脚本或降低系统防护

* **行为序列与强迫交互**：
  1. 面对系统的预览警示与权限弹窗，攻击者会采取欺骗性结构与社工话术削弱受害者审查意愿：在恶意 `Shortcuts` 中，通过堆砌大量无害的提示框、变量赋值或常规文本动作，将真正危险的脚本执行（如 `Run Shell Script`）、网页脚本注入（`Run JavaScript on Webpage`）或数据外发网络请求夹杂在冗长流程中，同时搭配“点击始终允许（`Always Allow`）以免每次弹窗中断”的引导语。
  2. 当快捷指令首次尝试在特定网站域名运行 `Run JavaScript on Webpage` 时，系统会弹出提示明确告知脚本可访问页面上的密码、电话号码或信用卡等敏感信息并要求用户点击 `Allow` 授权；而伪装 VPN/加速器的应用则会以“驱动或代理核心组件未就绪”为由，诱导用户在系统设置中批准其 `NetworkExtension` / `EndpointSecurity` 系统扩展，极端情况下甚至制作图文教程诱导用户重启进入恢复模式手动关闭保护以加载未受信任的内核扩展。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：隐私数据外泄、网络流量劫持与运行时静态/动态审计边界

* **行为序列与强迫交互**：
  1. 一旦受害者忽略未审核警告并放行恶意快捷指令的敏感数据权限（如定位、`Safari` 网页数据或终端执行权限），攻击者即可在合法自动化壳层掩护下读取本地文件、窃取社交网站敏感会话或外发设备数据；而低信誉应用一旦获批 `NetworkExtension` 或 `EndpointSecurity` 扩展，便可接管本地网络流量（DNS 代理、内容过滤）或监控系统进程与文件事件。
  2. 端侧检测应重点结合两条官方机制实施防御：对外部导入的 `Shortcuts` 深度审计其是否隐蔽包含 `Run Shell Script`、`Run JavaScript on Webpage` 及外发网络动作；对非受管终端上发起 `NetworkExtension`、`EndpointSecurity` 激活请求或引导降低启动安全策略加载 `Kext` 的低信誉应用实施强风险警示与阻断。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Securely extending the kernel in macOS - Apple Support](https://support.apple.com/guide/security-pdf/securely-extending-the-kernel-sec8e454101b/web)
  * [Secure features in the Shortcuts app - Apple Support](https://support.apple.com/guide/security-pdf/secure-features-in-the-shortcuts-app-secec043bdae/web)
