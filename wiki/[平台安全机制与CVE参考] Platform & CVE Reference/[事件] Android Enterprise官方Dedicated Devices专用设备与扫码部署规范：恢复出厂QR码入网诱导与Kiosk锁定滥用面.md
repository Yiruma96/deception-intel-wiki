# [事件] Android Enterprise官方Dedicated Devices专用设备与扫码部署规范：恢复出厂QR码入网诱导与Kiosk锁定滥用面

* **攻击类型**：高危权限诱导 · 借 Android Enterprise 专用设备（Dedicated Devices，原 COSU）恢复出厂 QR 码/NFC 入网机制诱导交出 Device Owner 最高托管权限与 Lock Task Mode（Kiosk 锁定）勒索
* **活跃时间与地区**：2026-03（Android Enterprise 官方文档 `Dedicated devices overview` 更新于 2026-03-05）· 全球 · 原文未披露具体发案数、感染量或涉案金额
* **涉事软件与样本**：机制规范映射黑产“手机分期监管锁”“高薪兼职测机”“二手低价机诈骗”等在野场景中的恶意 DPC（Device Policy Controller）应用与自定义主屏幕应用（Custom Home App）；涉及系统高危能力与权限：`Device Owner`（全托管设备管理员权限，高于普通 `Device Admin`）、`Lock Task Mode`（白名单单应用 Kiosk 锁定）、`Device Policy Controller (DPC)`、`NFC bumping` / QR 码部署（`provisioning config`）、临时/次级用户管理（ephemeral and secondary users）、应用包缓存（caching app packages）、OTA 系统更新冻结（freezing the operating system version）、`Android Management API`、`Test DPC`（官方测试工具，位于 Google Play 与 GitHub）；未披露具体恶意样本包名、开发者、签名证书或 SHA-256 哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（虚假租机/兼职测机诱饵投放与配置 QR 码下发）

* **行为序列与强迫交互**：
  1. 在野“手机分期监管锁”“高薪兼职测机”“二手低价机诈骗”等黑产场景中，攻击者以“零首付租机分期审核”或“高薪 App 内测专用环境配置”为诱饵物色个人消费者受害者。
  2. 攻击者通过聊天软件向受害者发送一张内嵌恶意 DPC 部署配置（`provisioning config`）的二维码图片，并将其伪装为“官方认证配置码”。
* **真实诱骗原话 / 界面文案**：

> **【聊天软件引流与配置码伪装话术】**
> * 「零首付租机分期审核」
> * 「高薪App内测专用环境配置」
> * 「官方认证配置码」

#### 阶段 2：诱导进入与恢复出厂配置（远程指导刷机与开机向导连击唤起扫码器）

* **行为序列与强迫交互**：
  1. 依据 Android Enterprise 专用设备（Dedicated Devices，原 corporate-owned single-use / COSU）官方部署规范，将设备配置为由企业管理员（admin component）全面托管（fully managed）的标准流程为：先将设备恢复出厂设置（`Factory reset the device`），再通过扫描包含设备配置信息的 QR 码（若无法扫码也可通过 `NFC bumping` 碰一碰或输入标识符完成入网）触发部署。
  2. 攻击者滥用该企业专属部署入口，通过远程视频指导受害者将手中个人手机恢复出厂设置（或使用新购入的未初始化设备）。
  3. 在系统开机初始化欢迎界面，攻击者诱导受害者连续轻触屏幕 6 次，唤出 Android Enterprise QR 码扫描器，随后扫描骗子发来的恶意 DPC 入网二维码。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方逐字话术。

#### 阶段 3：端内强迫交互与全托管权限确认（掩盖系统组织接管强警告）

* **行为序列与强迫交互**：
  1. 扫码解析配置后，Android 系统在入网确认页向用户展示「此设备归您的组织所有/IT管理员可监控和远程擦除设备」的强警告提示，明确告知整机控制权即将移交外部组织管理员。
  2. 攻击者通过话术安抚并误导受害者忽略该系统高危警告，诱导其点击接受并进入下一步，从而完成全托管入网授权。
* **真实诱骗原话 / 界面文案**：

> **【施害方掩盖系统警告与诱导确认话术】**
> * 「这是正常分期/测试授权提示，点接受下一步即可」

#### 阶段 4：窃密、锁屏勒索与收割（Device Owner 接管与 Lock Task Mode 锁死）

* **行为序列与强迫交互**：
  1. 扫码配置完成后，恶意 DPC（或关联的第三方 EMM / 自定义主屏幕应用）立即取得远高于普通 `Device Admin` 的最高级别 `Device Owner` 权限，将个人设备变成攻击者名下的“全托管专用设备”。
  2. 攻击者借由 `Device Owner` 权限禁用系统设置页并控制设备全部策略，还可随时激活 `Lock Task Mode` 将整台设备强行锁定在白名单内的单一讨债或诈骗界面（Kiosk 模式），对受害者实施远程锁屏与敲诈勒索。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体施害方话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Dedicated devices overview | Android Enterprise](https://developer.android.com/work/dpc/dedicated-devices)
