# [事件] Android 13企业安全变更（2026-10更新）：Wi-Fi与蓝牙安全日志标准化与废弃配网自定义徽标（PROVISIONING_LOGO_URI）防假企业配网仿冒

* **攻击类型**：高危权限诱导 · Android Enterprise 设备所有者（Device Owner）配网仿冒与离线配网防御机制基线
* **活跃时间与地区**：Android 13（API 级别 33）及更高版本起生效（文档收录核验于 2026-12） · 全球 · 涉及所有采用 Android Enterprise 公司自有设备（Corporate-owned devices）配网流程的终端及 EMM 解决方案
* **涉事软件与样本**：Android 13（API 级别 33+）Enterprise 管理框架；涉及核心 API 与日志组件：`SecurityLog`（满足 `Common Criteria Protection Profile for Mobile Device Fundamentals (PP_MDF)` 要求）、`DevicePolicyManager.EXTRA_PROVISIONING_ALLOW_OFFLINE`（`"android.app.extra.PROVISIONING_ALLOW_OFFLINE"`）与已废弃常量 `android.app.extra.PROVISIONING_LOGO_URI`；无单独披露恶意包名或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：企业配网初始化与自定义徽标（`PROVISIONING_LOGO_URI`）能力收回

* **行为序列与强迫交互**：
  1. 在 Android 13（API 级别 33）之前，设备配置流程曾支持通过 `android.app.extra.PROVISIONING_LOGO_URI` 在配网界面加载自定义企业徽标（Logo），这为非授权或流氓设备策略控制器（DPC）在设备配网界面仿冒知名机构徽标提供了界面伪装面。
  2. 自 Android 13（API 级别 33）及更高版本起，系统**彻底废弃 `android.app.extra.PROVISIONING_LOGO_URI`**，在设备配网（provisioning）流程中不再支持任何形式的徽标自定义，从系统界面层消除了配置页自定义品牌 Logo 仿冒的入口。
* **真实诱骗原话 / 界面文案**：原文为 Android Enterprise 官方平台安全变更规范，未披露具体施害方诱骗话术。

#### 阶段 2：强制默认联网配网校验与离线配网显式标记限制

* **行为序列与强迫交互**：
  1. 自 Android 13（API 级别 33）及更高版本起，在默认行为下，配置公司自有设备（corporate-owned devices）时**必须连接到互联网**才能完成配网。
  2. 若 EMM 确需在无互联网或封闭网络环境中配置设备，必须在配置 Intent 的 extra 参数中显式声明 `DevicePolicyManager.EXTRA_PROVISIONING_ALLOW_OFFLINE = "android.app.extra.PROVISIONING_ALLOW_OFFLINE"`；系统明确提示在无联网状态下配置会导致部分功能缺失，仅限部署环境确无网络访问条件时使用。
  3. 该行为变更压缩了黑灰产或恶意 DPC 在完全断网环境中静默完成设备控制权接管并逃避云端策略/完整性校验的操作空间。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱骗话术。

#### 阶段 3：Wi-Fi 与蓝牙审计事件迁入标准化 `SecurityLog`

* **行为序列与强迫交互**：
  1. 为在端侧统一审计输出格式以满足通用准则移动设备基础保护轮廓（`Common Criteria Protection Profile for Mobile Device Fundamentals`，简称 `PP_MDF`）合规要求，Android 13 将此前仅输出至普通 `Logcat` 的审计事件正式纳入系统级 `SecurityLog`。
  2. 新增的 `SecurityLog` 审计事件重点覆盖 **Wi-Fi 连接**与 **蓝牙连接**活动，使企业审计或安全检测机制能够通过标准安全日志接口追溯配网及日常运行期间的无线连接变更，防止相关线索随 Logcat 环形缓冲区覆盖而丢失。
* **真实诱骗原话 / 界面文案**：原文未披露具体施害方诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **离线配置显式标志位（Android 13+ 默认要求联网，离线须显式声明）**：
```java
DevicePolicyManager.EXTRA_PROVISIONING_ALLOW_OFFLINE = "android.app.extra.PROVISIONING_ALLOW_OFFLINE"
```

* **彻底废弃的配网自定义徽标接口**：
  * `android.app.extra.PROVISIONING_LOGO_URI`：在 Android 13（API 级别 33）及更高版本中完全废弃（deprecated / no longer supported），配置流程不再支持徽标自定义。

* **审计接口标准化（`PP_MDF` 合规）**：
  * 将原仅存于 `Logcat` 的 Wi-Fi 与蓝牙连接事件标准化迁移至 `SecurityLog`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android 13 中的企业功能新变化 | Android Enterprise](https://developer.android.com/work/versions/android-13?hl=zh-cn)
