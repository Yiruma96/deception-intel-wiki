# [事件] Google 2026年12月安卓防诈更新正式禁止陌生通话期间开启开发者选项封堵电话诱导无线调试与ADB控屏链

* **攻击类型**：高危权限诱导 / 通话期间社交工程诱导开启系统开发者选项、无障碍服务与关闭安全防护（叠加 AI 辅助话术与冒充可信联系人欺诈）
* **活跃时间与地区**：2026年12月1日公布（Android 12+ 端侧 Fake call detection 自 2026 年 6 月上线至 12 月已在半年内标记逾 100 万次疑似冒充联系人诈骗来电；12 月扩展至印度实现全球覆盖，Google Messages Scam Detection 扩展至印度与日本，Phone by Google Scam Detection 覆盖 15 个市场及美加日印部分三星 Galaxy 设备，Take a Message 端侧语音留言检测扩展至印度、日本、德国、法国、西班牙、意大利及加拿大共 7 个区域；Advanced Protection 专家特性随 12 月季度更新登陆 Android 17） · 全球
* **涉事软件与样本**：涉诈利用的系统高危入口包括 Android 开发者选项（Developer Options，对应黑产诱导开启无线调试/USB 调试与 ADB 控屏路径）、无障碍服务（Accessibility）、Google Play Protect 开关、锁屏快捷设置磁贴（Quick Settings tiles）与冒充可信联系人来电；防御侧载体为 Android 17 12月季度平台更新、Phone by Google（含 Pixel 11+ 美国端侧 Gemini Nano 驱动 Call Screen）、Google Messages 与 Advanced Protection（Expert features）；报告未披露具体恶意应用包名、哈希或域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（冒充可信联系人与 AI 辅助陌生来电接触）

* **行为序列与强迫交互**：
  1. 诈骗分子借助 AI 工具提升欺诈规模与话术复杂度，一方面通过陌生号码发起模糊试探性语音来电或垃圾语音留言，另一方面在通话中伪装并冒充受害者通讯录中的可信联系人（imposter scams）建立信任。
  2. 自 2026 年 6 月在 Android 12+ 面向全球多数国家上线以来，Google 的虚假来电检测（Fake call detection）已累计标记超过 100 万次疑似冒充联系人的欺诈来电；2026 年 12 月该功能扩展至印度后已实现全球覆盖。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 攻击者在来电中企图伪装成受害者信任的联系人身份（appear to be a trusted contact），或在陌生来电中被追问身份时给出含糊其辞的说辞（when unknown callers are vague）以诱使受害者接听并进入通话诱导流程。

#### 阶段 2：诱导绕过系统防线（从无障碍 / Play Protect 转向引导开启开发者选项）

* **行为序列与强迫交互**：
  1. 在此前的 Android 安全基线中，系统已限制用户在与陌生联系人通话期间开启无障碍服务（Accessibility）或关闭 Google Play Protect，导致黑产传统的“电话手把手教开无障碍+关闭 Play Protect”链条受阻。
  2. 为绕过上述通话期限制，诈骗团伙在实时通话中将社工诱导目标转移至系统另一高危攻击面——指导受害者在系统设置中连点版本号并开启「开发者选项（Developer Options）」，企图由此继续引导开启无线调试或 USB 调试以建立 ADB 级控屏通道。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：系统级通话期阻断与锁屏/外设防线加固

* **行为序列与强迫交互**：
  1. 针对攻击者在通话期间试图利用开发者选项的对抗趋势，Google 在 2026 年 12 月 Android 防诈更新中正式追加「通话期间禁止开启开发者选项（blocking developer options during a call）」，与既有的陌生通话期禁止开启无障碍服务、禁止关闭 Play Protect 共同构成通话态系统高危配置闭环封堵。
  2. 与此同时，针对锁屏态与高风险受针对人群的端侧渗透途径，Android 17 12 月更新新增特定快捷设置磁贴（Quick Settings tiles）锁屏点击强制身份验证功能；并在 Advanced Protection 中设立专家级开关（Expert features），将入侵日志（Intrusion Logging）、USB 保护（USB protection）与关闭 Wi-Fi 自动重连（turning off Wi-Fi auto-reconnect）纳为高风险用户可单独开启的加固项（同时支持最长 3 小时临时暂停并自动恢复，以及 Android Enterprise 企业策略托管）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：端侧 AI 来电对话甄别与信息协同防御

* **行为序列与强迫交互**：
  1. 在来电接入与留言环节，Google 在美国率先面向 Pixel 11 及更新机型（含配对 Pixel Watch）上线由端侧 Gemini Nano 驱动的升级版 Call Screen：无论自动或手动筛选，端侧模型均可在陌生来电者表述含糊时进行更自然的对话式追问并实时流式呈现文字转录，在通话建立前滤除自动化诈骗、骚扰与机器人呼叫。
  2. 对于未接或拒接的来电，Take a Message 在设备端本地完成语音留言反诈检测（12 月扩展至印度、日本、德、法、西、意、加等 7 个区域）；同时 Google Messages 与 Phone by Google 的端侧 Scam Detection 同步覆盖印度、日本等亚洲及全球核心市场，在不上传隐私的前提下阻断复杂对话式欺诈。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [New advanced security and scam protection features for Android - Google Blog](https://blog.google/security/new-android-security-features-dec-2026)
