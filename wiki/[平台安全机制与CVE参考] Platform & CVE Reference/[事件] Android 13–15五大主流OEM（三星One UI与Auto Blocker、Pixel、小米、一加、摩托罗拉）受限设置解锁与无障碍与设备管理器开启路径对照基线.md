# [事件] Android 13–15五大主流OEM（三星One UI与Auto Blocker、Pixel、小米、一加、摩托罗拉）受限设置解锁与无障碍与设备管理器开启路径对照基线

* **攻击类型**：高危权限诱导 · 跨厂商“受限设置（Restricted Settings）”解锁、自动阻止程序（Auto Blocker）关闭与无障碍（Accessibility Services）/ 设备管理器（Device Admin）开启交互状态机基线
* **活跃时间与地区**：Android 13、Android 14、Android 15 及更高版本（文档核验至 2026-06 / CleanBrowsing Android App v8.0 指南） · 全球 · 覆盖三星（One UI 5.x/6.x/7.x）、Google Pixel（Stock Android 13–15）、小米（MIUI 14+ / HyperOS）、一加（OxygenOS 13–15）、OPPO（ColorOS 13+）、摩托罗拉（Near-stock Android）及华为（HarmonyOS 3.x / HarmonyOS NEXT）
* **涉事软件与样本**：参考示例应用为 `CleanBrowsing`（Android v8.0）；涉及系统关键机制与辅助工具：`Restricted Settings`、Android 15 `Enhanced Confirmation Mode`、三星 `Auto Blocker`（Galaxy S24、Z Fold6、Z Flip6 及后续机型）、第三方会话式安装器 `SAI (Split APK Installer)`（Google Play 在架，用于在 OxygenOS 15 绕过三点菜单缺失）；涉及高危权限：`Accessibility Services`、`Device Admin`；无恶意样本包名或哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：前置侧载安装与三星 Auto Blocker / 华为系统限制差异

* **行为序列与强迫交互**：
  1. 在 Android 13 及以上版本中，所有非 Google Play 商店安装（即侧载 / sideloaded）的 APK 默认受到 `Restricted Settings` 保护，无法直接开启无障碍服务（Accessibility Services）和设备管理器（Device Admin）；Android 12 及更早版本无此限制。
  2. **安装方式前置条件**：必须通过文件管理器（如 My Files、Files 等）直接点击 APK 完成侧载安装，系统才会将其标记为侧载应用；若通过 ADB 安装，部分设备不会将其正确注册进受限设置流程，导致应用无法出现在无障碍已安装应用列表中。
  3. **三星 One UI 6.1.1+（Galaxy S24、Z Fold6、Z Flip6 及后续机型）前置解锁**：系统默认启用 `Auto Blocker` 完全拦截侧载安装。诱导或配置侧载应用前，必须先进入 `Settings > Security and privacy > Auto Blocker`，将 `Auto Blocker` 切换为 `Off`。
  4. **一加 OxygenOS 15（Android 15）特殊绕过路径**：一加在 OxygenOS 15 中移除了应用信息页右上角三点菜单（⋮），导致标准受限设置解锁流程失效。替代路径为从 Google Play 商店安装会话式安装器 `SAI (Split APK Installer)`，再使用 `SAI` 安装目标 APK——系统会将其视为类应用商店的会话安装来源，从而完全跳过 `Restricted Settings` 限制，直接放行无障碍权限。
  5. **华为 HarmonyOS 差异**：基于 Android 的旧版 HarmonyOS 3.x 不采用标准受限设置流程，而是在 `Settings > Apps > Apps > <目标应用> > Permissions` 中管理权限；HarmonyOS NEXT 则完全封锁侧载，仅允许通过华为应用市场（AppGallery）安装。
* **真实诱骗原话 / 界面文案**：原文为跨厂商权限配置技术基线文档，未披露具体施害方诱骗话术。

#### 阶段 2：故意触发“受限设置”阻断弹窗以激活隐藏解锁入口

* **行为序列与强迫交互**：
  1. **关键前置机制**：“Allow restricted settings（允许受限设置）”菜单选项**默认处于隐藏状态**，必须先故意尝试开启受限权限并遭到系统拦截，Android 才会登记该应用的解锁需求并显现菜单入口。
  2. **各主流 OEM 触发路径对照**：
     * **通用 / 三星 One UI 5.x**：`Settings > Accessibility > Installed apps`（部分机型为 `Downloaded apps` 或 `Installed services`）→ 找到目标应用并尝试打开开关。
     * **Google Pixel（Stock Android 13–15）与摩托罗拉（Near-stock）**：`Settings > Accessibility > Downloaded apps` → 尝试打开开关（Android 15 的 `Enhanced Confirmation Mode` 会增加额外确认提示）。
     * **小米（MIUI 14+ / HyperOS）**：`Settings > Additional settings > Accessibility > Downloaded apps` → 尝试打开开关（若遇全屏手势叠加冲突提示 `"An overlapping app is blocking access to settings"`，需临时前往 `Settings > Display > Full screen display > Buttons` 切回按键导航）。
     * **一加（OxygenOS 13–14）**：`Settings > Accessibility > Installed services` → 尝试打开开关。
     * **OPPO（ColorOS 13+）**：`Settings > Accessibility > Installed apps` → 尝试打开开关。
  3. 点击开关后系统弹出阻断对话框，显示 `"Restricted setting — For your security, this setting is currently unavailable"`，点击关闭（Dismiss）该对话框以完成触发登记。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱骗话术。（系统触发弹窗原文为 `"Restricted setting — For your security, this setting is currently unavailable"`；小米手势叠加冲突系统提示为 `"An overlapping app is blocking access to settings"`。）

#### 阶段 3：跳转“应用信息”三点菜单或直出项解锁“允许受限设置”

* **行为序列与强迫交互**：
  1. 触发拦截弹窗后，跳转至目标应用的“应用信息（App Info）”页面（快捷路径为在桌面长按应用图标选择 `"App info"`；若仍未出现三点菜单，可先打开再彻底关闭并从最近任务中清除该应用后重试）：
     * **三星 One UI 5.x**：`Settings > Apps > <目标应用>` → 点击右上角三点菜单（⋮）→ 选择 `"Allow restricted settings"`。
     * **三星 One UI 6.x（Android 14）**：部分版本取消三点菜单，需在 `<目标应用>` 的 App Info 页面向下滚动，直接点击可见列表项 `"Allow restricted settings"`。
     * **Google Pixel / 摩托罗拉**：`Settings > Apps > See all apps > <目标应用>` → 点击右上角三点菜单（⋮）→ 选择 `"Allow restricted settings"`。
     * **小米（MIUI 14+ / HyperOS）**：`Settings > Apps > Manage apps > <目标应用>` → 点击右上角三点菜单（⋮）→ 选择 `"Allow restricted settings"`。
     * **一加（OxygenOS 13–14）**：`Settings > Apps > App info > <目标应用>` → 点击右上角三点菜单（⋮）→ 选择 `"Allow restricted settings"`。
     * **OPPO（ColorOS 13+）**：`Settings > Apps > App management > <目标应用>` → 点击三点菜单（⋮）或向下滚动直接选择 `"Allow restricted settings"`。
  2. 系统要求输入本机锁屏凭据（PIN 码、图案或指纹）进行身份确认，验证通过后即解除该应用的受限状态。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱骗话术。

#### 阶段 4：返回开启无障碍、激活设备管理器及厂商保活白名单配置

* **行为序列与强迫交互**：
  1. **开启无障碍服务**：返回各厂商对应的 `Accessibility > Installed apps / Downloaded apps / Installed services`，再次打开目标应用开关并在系统确认提示中点击 `Allow`，随后按返回键（Back button）退回宿主应用界面。
  2. **激活设备管理器（Device Admin）防卸载**：宿主应用检测无障碍已授予后，继续引导进入系统设置激活 `Device Admin` 权限（在 CleanBrowsing 场景中用于防止未授权卸载，而在恶意软件场景中用于阻断卸载与锁屏）。由于 Android 在开启 Device Admin 后**不会自动跳转回原应用**，界面流程通常引导用户手动按下设备返回键（Back button）回到应用内。
  3. **厂商后台保活与免杀设置（防止后台服务被终止）**：
     * **三星**：`Settings > Apps > <目标应用> > Battery` → 选择 `"Unrestricted"`。
     * **小米**：`Settings > Apps > Manage apps > <目标应用> > Battery saver` → 选择 `"No restrictions"`，并在系统 `Security`（安全中心）应用中添加至 `Autostart`（自启动）白名单（注：部分 HyperOS 系统更新后会自动关闭无障碍服务）。
     * **OPPO**：`Settings > Battery > App battery management > <目标应用>` → 选择 `"Allow background activity"` 并关闭 `"Auto-optimize"`。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱骗话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [How to Allow Restricted Settings on Android 13+ (Multi-OEM UI Flow Reference) - CleanBrowsing](https://cleanbrowsing.org/support/mobile/disable-restricted-settings-android)
