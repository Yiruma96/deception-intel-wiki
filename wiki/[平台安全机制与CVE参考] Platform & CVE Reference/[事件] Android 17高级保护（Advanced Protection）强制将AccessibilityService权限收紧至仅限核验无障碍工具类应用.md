# [事件] Android 17高级保护（Advanced Protection）强制将AccessibilityService权限收紧至仅限核验无障碍工具类应用

* **攻击类型**：高危权限诱导与无障碍服务（`AccessibilityService`）滥用 · 恶意应用借无障碍权限读取屏幕敏感数据、静默植入恶意软件及阻断卸载的系统级封堵架构（同步涵盖物理 USB 劫持、Chrome WebGPU 浏览器漏洞利用与暴力认证试探防护）
* **活跃时间与地区**：2026-10-01（Google 官方安全博客由产品总监 Il-Sung Lee 署名发布；Advanced Protection 最初于 2025 年随 Android 16 推出，六项新特性于 2026 年 10 月随 Android 17 落地）· 全球（面向高风险、易受攻击及注重安全的群体，包括政要官员、记者与公众人物）· 披露 6 项全新端侧安全特性；其中入侵日志（Intrusion Logging）在云端端到端加密滚动保留 12 个月后自动删除；USB 防护覆盖 Pixel 6+ 及部分指定 Android 17 设备，失败认证锁定（Failed Authentication Lock）覆盖部分指定 Android 17 设备，其余特性覆盖所有 Android 17 设备
* **涉事软件与样本**：Google Android 系统级安全功能更新报告（非单一恶意软件样本），核心涉及 **Android Advanced Protection（高级保护）** 及其跨应用锁定的系统与原生组件：`AccessibilityService` API（无障碍保护策略强制限定为经核验的 `Accessibility Tools` 类别应用）、Chrome（默认禁用 `WebGPU`）、Google Messages、Phone by Google、Google Play Protect 与 Scam Detection（开启后不可被禁用）。博客示例设置截图显示的测试 Google 账号为 `camille.walsh@gmail.com`。无独立恶意 APK 样本与哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：高危人群与欺诈目标的端侧权限及物理暴露基线

* **行为序列与强迫交互**：
  1. 针对政要官员、记者、公众人物及普通易受骗群体，攻击者长期结合电信诈骗、浏览器漏洞利用、恶意充电站/硬件配件物理接入以及恶意应用高危权限诱导实施监控与盗窃。
  2. Google 在报告中指出，滥用 **`AccessibilityService` API** 仍然是攻击者实施欺诈与诈骗的主要攻击向量（primary vector）：由于无障碍服务本身设计用于直接与屏幕内容交互，恶意程序一旦诱获该权限，即可直接读取屏幕上的敏感数据、擅自安装其他恶意软件，甚至拦截用户操作以阻止自身被卸载。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：一键开启高级保护（Advanced Protection）基线锁定与 WebGPU 降面

* **行为序列与强迫交互**：
  1. 用户通过单一总开关启用最初在 Android 16 引入并在 **Android 17** 全面升级的 **Advanced Protection（高级保护）** 模式，一次性将设备安全防御拉升至最高等级。
  2. 模式开启后，系统自动联动强化 Chrome、Google Messages 与 Phone by Google 等核心通信与浏览应用的安全策略，并确保 Google Play Protect 与 Scam Detection（诈骗检测）等基础安全防线处于锁定开启状态而无法被停用。
  3. 同步在 Chrome 浏览器中实施 **Disable WebGPU（禁用 WebGPU）**：虽然 WebGPU 可提供高性能网页图形渲染，但复杂的硬件加速 Web 技术也会扩大攻击面；在高级保护模式下自动关闭 WebGPU，可减少用户暴露于复杂浏览器漏洞利用的风险。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：AccessibilityService 类别白名单硬隔离与物理端口/认证锁死

* **行为序列与强迫交互**：
  1. **无障碍保护（Accessibility Protection）**：在 Android 17 设备上启用高级保护后，系统自动将 `AccessibilityService` API 的访问权限**严格限定给经过核验并归类为“无障碍工具（Accessibility Tools）”的合规应用**。伪装成普通应用或侧载工具的欺诈软件即便试图引导用户开启无障碍服务，其授权通路亦会被系统强制关闭，同时不干扰真实残障辅助工具的正常运作。
  2. **USB 防护（USB Protection）**：针对恶意充电站或未授权硬件配件的物理窃密风险，设备在锁屏状态下接入任何新的物理 USB 连接时默认强制限定为“仅充电（charging only）”模式，彻底阻断未经授权的 USB 数据传输（锁屏前已建立的既有连接保持不变；目前适用于 Pixel 6+ 及指定 Android 17 设备）。
  3. **失败认证锁定（Failed Authentication Lock）**：为抵御物理篡改与密码暴力破解试探，若用户或攻击者在系统设置或受保护应用内连续多次认证失败，设备将完全锁定（completely lock down），阻止进一步探测（适用于指定 Android 17 设备）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：端到端加密入侵日志（Intrusion Logging）取证与支持应用透明审计

* **行为序列与强迫交互**：
  1. **入侵日志（Intrusion Logging）**：针对疑似移动设备被攻陷后难以取证的问题，Google 联合民权与新闻自由组织在 Android 17 高级保护中首次引入持久化、保护隐私的移动取证日志机制（需用户在高级保护设置页单独手动选择开启）。开启后，系统会将设备连接记录、应用安装记录、屏幕解锁时间及部分浏览历史等安全与网络事件端到端加密存储在 Google 云端服务器中，防篡改且**仅用户本人**（或用户主动求助的可信专家）有权查看；日志按滚动 12 个月周期保留，到期自动删除。
  2. **查看支持应用（View Supporting Apps）**：高级保护新增透明度设置页面，允许用户精确查看哪些已安装应用正在检查其高级保护开启状态；应用开发者亦可通过状态通知自动为已开启高级保护的高风险用户激活应用内加强隐私与安全策略。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 4 实景（报告原图）：Android 高级保护“入侵日志（Intrusion logging）”手机设置界面，展示开启状态切换、端到端加密云端存储说明及记录设备连接、应用安装、屏幕解锁与浏览历史等取证范围](../assets/report_screenshots/p1_perm/blog-google-55d9b82c02_f2dbce0f.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [6 new Android Advanced Protection security features - Google Blog](https://blog.google/security/android-advanced-protection-updates)
