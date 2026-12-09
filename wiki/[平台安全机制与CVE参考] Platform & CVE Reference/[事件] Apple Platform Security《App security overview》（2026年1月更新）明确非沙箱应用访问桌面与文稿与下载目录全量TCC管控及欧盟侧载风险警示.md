# [事件] Apple Platform Security《App security overview》（2026年1月更新）明确非沙箱应用访问桌面与文稿与下载目录全量TCC管控及欧盟侧载风险警示

* **攻击类型**：高危权限诱导 · 非沙箱应用敏感目录访问控制（Desktop/Documents/Downloads）与侧载生态欺诈风险分析
* **活跃时间与地区**：2026 年 1 月 28 日（Apple 官方文档最新更新日期，涵盖 macOS 10.15+ 及欧盟《数字市场法案》实施周期） · 全球与欧盟地区（覆盖 iOS、iPadOS、macOS、tvOS、visionOS 与 watchOS；原文为平台安全总览文档，未披露具体发案数或涉案金额）
* **涉事软件与样本**：对照基准为 Apple 跨平台原生安全能力体系（App notarization、Kext exclude list、Mandatory Access Controls、Mandatory app code signing、System Integrity Protection、Gatekeeper、Application firewall、eficheck、Packet Filter `pf`、File Quarantine、Plug-in unapproved list、Safari extension unapproved list 与 XProtect/YARA signatures）；对抗对象为通过互联网下载或欧盟替代应用市场/授权开发者网站侧载渠道分发、试图访问 Desktop/Documents/Downloads 目录或实施欺诈的恶意应用（原文未披露具体恶意样本包名或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：互联网分发与欧盟替代分发/侧载渠道风险暴露

* **行为序列与强迫交互**：
  1. 在 iPhone 与 iPad 上，Apple 传统设计原则聚焦于集中分发、代码签名与严格沙盒（strict sandboxing），以提供最严密的控制；而为响应《数字市场法案》（Digital Markets Act, DMA）要求，欧盟（EU）用户如今可以从替代应用市场（alternative app marketplaces）以及直接从授权开发者的网站安装应用。
  2. 为降低欧盟侧载引入的新增风险，Apple 配套实施了应用公证（Notarization for apps）、市场开发者授权（authorization for marketplace developers）、替代支付披露（disclosures on alternative payments）以及向用户展示 Apple 已验证应用信息的安装确认界面（install confirmations）。即便如此，Apple 在 2026 年 1 月更新的指南中明确警示：在替代分发生态下，用户依然面临显著更高的恶意软件（malware）、欺诈与骗局（fraud and scams）、非法与有害内容以及其他隐私和安全威胁暴露面。
  3. 而在 macOS 生态中，用户本就常从互联网直接下载并运行 App Store 之外的软件，攻击者亦借非商店渠道投递未启用应用沙盒（非沙箱）的第三方安装包，试图绕开集中商店审核直接接触终端用户数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：规避公证与基础恶意软件拦截并落地非沙箱进程

* **行为序列与强迫交互**：
  1. 为保障互联网下载安全，macOS 叠加了多层防护：默认要求 macOS 10.15 及以上版本的 Mac 应用必须经过 Apple 公证（Notarization）方能启动运行（以在无需强制通过 App Store 的前提下确保不含有已知恶意软件），并同时依赖强制代码签名、Gatekeeper、File Quarantine、不可用插件/Safari 扩展阻止列表、Kext 排除列表以及 XProtect/YARA 特征签名来阻断和清除恶意程序。
  2. 在此防线之外，若攻击者利用尚未纳入 XProtect/YARA 特征库的新型非沙箱变种，或结合欺诈性安装引导诱导用户下载启动非商店来源的非沙箱程序，恶意进程落地后虽不受完整 App Sandbox 容器隔离，但仍需面对系统对关键用户数据区域施加的独立访问边界。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：非沙箱应用触碰桌面/文稿/下载目录触发全量权限受控门禁

* **行为序列与强迫交互**：
  1. Apple 在总览中重点强调：除了跨平台的沙盒（sandboxing）隔离外，macOS 对关键区域的数据本身实施直接保护——**无论尝试访问的应用自身是否处于沙盒中（whether the apps attempting access are themselves sandboxed or not）**，用户对**桌面（Desktop）**、**文稿（Documents）**、**下载（Downloads）**以及其他关键受保护目录中的文件访问均保留完整控制权。
  2. 这意味着即便恶意软件以非沙箱形态运行，也无法静默直接遍历读取受害者的桌面、文稿与下载文件夹；当其试图触碰上述目录采集个人文档、账单或本地安装包时，必然触发操作系统级文件访问授权拦截。
  3. 攻击者为突破该层授权控制，通常需在端内配合界面操作借口诱导用户对敏感目录点击“允许”放行，或试图转向未受同类目录策略直接覆盖的其他路径寻找可乘之机。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：关键目录失守风险与跨层原生防御对照矩阵

* **行为序列与强迫交互**：
  1. 一旦用户被误导授予非 App Store 非沙箱应用对 Desktop、Documents、Downloads 等关键目录的访问权，恶意进程即可在合法用户授权掩护下批量读取敏感文档并窃取隐私数据；在欧盟侧载场景下，替代支付提示与非官方分发来源的交互复杂度进一步放大了欺诈诱导风险。
  2. 对照 Apple 官方给出的 macOS 12 项原生能力清单（App notarization、Kext exclude list、Mandatory Access Controls、Mandatory app code signing、System Integrity Protection、Gatekeeper、Application firewall、eficheck、Packet Filter `pf`、File Quarantine、Plug-in/Safari extension unapproved list、XProtect/YARA signatures），端侧检测应将刚通过互联网或侧载渠道落地、且频繁请求 Desktop/Documents/Downloads 目录访问权的非沙箱新应用列为重点高风险信息窃取核查对象。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [App security overview - Apple Platform Security](https://support.apple.com/guide/security/app-security-overview-sec35dd877d0/web)
