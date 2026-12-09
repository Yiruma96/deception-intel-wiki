# [事件] MITRE ATT&CK Android设备管理员权限滥用规范（T1626.001，2026-05更新）：结合输入注入静默自批Device Admin实现锁机勒索、擦除与防卸载

* **攻击类型**：滥用提权控制机制——设备管理员权限（MITRE ATT&CK Mobile `T1626.001`：`Abuse Elevation Control Mechanism: Device Administrator Permissions`，所属战术 `Privilege Escalation`，母技术 `T1626`，战术类型 `Post-Adversary Device Access`，MTC 编号 `APP-22`）——恶意应用通过诱导用户点击运行时系统弹窗、修改系统设置或结合输入注入（`Input Injection`）零交互程序化自批 Android 设备管理员（Device Admin）权限，进而执行阻碍应用卸载、禁用全部摄像头、重设密码锁机拒绝服务及恢复出厂设置毁证等高危控制操作
* **活跃时间与地区**：MITRE ATT&CK `T1626.001` 条目创建于 2022 年 4 月 1 日，最后修订于 2026 年 5 月 12 日（版本 `1.1`） · 全球 Android 终端（参考文献覆盖印巴冲突关联 `Confucius` 间谍行动、经 DNS 欺骗分发的 `XLoader` 行动，以及全球银行木马与 Rooting 恶意软件传播行动） · 共收录 **9 个在野恶意软件家族实例（Procedure Examples）**
* **涉事软件与样本**：
  * **涉事恶意家族（共 9 个 `S` 编号家族）**：
    * `AbstractEmu`（`S1061`，可修改系统设置直接赋予自身设备管理员权限）
    * `Asacub`（`S0540`，可请求设备管理员权限）
    * `Crocodilus`（`S9004`，具备请求设备管理员权限的能力）
    * `Exobot`（`S0522`，可请求设备管理员权限）
    * `GPlayed`（`S0536`，可请求设备管理员权限）
    * `Hornbill`（`S1077`，可请求设备管理员特权）
    * `Red Alert 2.0`（`S0539`，可请求设备管理员权限）
    * `Sunbird`（`S1082`，可请求设备管理员特权）
    * `XLoader for Android`（`S0318`，请求 Android 设备管理员访问权限）
  * **受滥用系统接口与高危 API**：Android 设备管理接口（Device Administration API / `DevicePolicyManager`）、`DevicePolicyManager.getPermissionGrantState()`、`DevicePolicyManager.resetPassword()`、`DevicePolicyManager.lockNow()`、`DevicePolicyManager.wipeData()`、`DevicePolicyManager.setCameraDisabled()`、`PackageManager`
  * **具体包名、哈希与 C2 指标**：本条目为 MITRE ATT&CK 技术规范，原文未逐一列出各样本独立包名、C2 域名或文件哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：发起设备管理员权限请求或篡改系统设置铺垫

* **行为序列与强迫交互**：
  1. 在 Android 系统机制下，设备管理员（Device Administrator）特权必须在**运行时（at runtime）**通过系统弹窗向用户展示该应用所申请的具体控制操作清单，并由用户明确批准。
  2. 大量银行木马与间谍家族（包括 `Asacub`、`Crocodilus`、`Exobot`、`GPlayed`、`Hornbill`、`Red Alert 2.0`、`Sunbird` 与 `XLoader for Android`）在运行期主动触发设备管理员权限请求，诱导用户批准其管理特权。
  3. 针对常规弹窗审批障碍，具备提权能力的恶意家族（如 `AbstractEmu` `S1061`）还可直接修改系统设置（modify system settings）为自身授予设备管理员特权。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（MITRE 原文仅指出系统会在运行时弹出窗口向用户展示应用申请的具体操作）。

#### 阶段 2：协同输入注入（Input Injection）绕过系统确认实现静默自批

* **行为序列与强迫交互**：
  1. 当面对展示敏感操作清单的系统运行时授权弹窗时，单独依赖用户手动同意存在被拒绝或警觉的风险。
  2. 依据 MITRE ATT&CK `T1626.001` 规范描述，攻击者可将设备管理员请求与其他技术——尤其是**输入注入（Input Injection）**——串联协同：恶意应用借助已控制的界面注入能力，在无需任何真实用户输入（without any user input）的情况下，于程序层面自动完成设备管理员权限的自我批准。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：滥用 Device Administration API 阻断应用卸载与禁用硬件外设

* **行为序列与强迫交互**：
  1. 成功激活 Device Admin 权限后，恶意程序获取了远超普通第三方应用的高阶设备控制权。
  2. **提高卸载阻力（Prevent Removal）**：借设备管理员保护机制显著提高受害者卸载该恶意应用的难度，使恶意载荷在设备端长期持久化驻留。
  3. **禁用设备摄像头**：通过调用 `DevicePolicyManager.setCameraDisabled()` 接口强行关闭设备上的全部摄像头（disabling all the device's cameras），阻断特定场景下的设备拍摄功能或配合企业策略对抗。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：篡改设备密码实施锁机勒索或强制恢复出厂毁灭取证

* **行为序列与强迫交互**：
  1. 在暴露风险升高或实施敲诈勒索阶段，攻击者直接调用高危设备管理控制接口实施破坏性处置：
     * **终端拒绝服务（Endpoint Denial of Service）**：调用 `DevicePolicyManager.resetPassword()` 与 `lockNow()` 强行重设设备锁屏密码并立即锁定屏幕，将合法机主彻底锁在设备之外；
     * **文件擦除与毁灭取证痕迹（File Deletion）**：调用 `DevicePolicyManager.wipeData()` 对设备执行恢复出厂设置（factory resetting），在清除用户全部本地数据的同时，一并销毁恶意软件在设备上的全部残留痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **MITRE 规范检测策略（`DET0630` / `AN1701`：Detection of Device Administrator Permissions）**：
  * **状态观测与关联原则**：针对 Android 平台，从已记录的管理状态、网络与审查证据中检测设备管理员权限滥用；将状态查询视为周期性观测而非纯实时事件，且不得仅凭管理状态单独推断未观测到的 API 调用、文件/进程活动或载荷内容。
  * **核心关联检测面**：
    1. **应用权限基线审查（Android Enterprise DPC / Application Vetting）**：结合 `DevicePolicyManager.getPermissionGrantState()` 与 `PackageManager` 清单及申请权限审计，核验非常规应用是否申报并获批设备管理权限；
    2. **激活后敏感 API 连续调用轨迹（Application Vetting / Instrumented Dynamic Analysis）**：通过动态 API 与运行时追踪，监测应用是否在**激活 Device Admin 后立即调用**以下高危方法，且**缺少 MDM 策略下发上下文或真实用户交互**：
       * `DevicePolicyManager.resetPassword()`（强改锁屏密码）；
       * `DevicePolicyManager.lockNow()`（立即锁屏）；
       * `DevicePolicyManager.wipeData()`（擦除数据/恢复出厂）；
       * `DevicePolicyManager.setCameraDisabled()`（禁用摄像头）。
  * **告警触发条件**：当检测到的执行序列或权限状态变化与设备/应用基线、已批准管理策略或预期用户工作流不相符时即触发告警。
* **官方缓解措施（MITRE ATT&CK Mitigations）**：
  * `M1006`（Use Recent OS Version）：使用较新版本的操作系统——MITRE 明确指出 **Android 7** 已引入系统安全变更（如收紧设备管理员重设已有密码的能力等），使设备管理员权限更难被恶意滥用；
  * `M1011`（User Guidance）：指导用户仔细审视每一次设备管理员权限请求；若遇到非预期的请求或无法识别的应用，应立即将其卸载。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Abuse Elevation Control Mechanism: Device Administrator Permissions, Sub-technique T1626.001 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1626/001)
