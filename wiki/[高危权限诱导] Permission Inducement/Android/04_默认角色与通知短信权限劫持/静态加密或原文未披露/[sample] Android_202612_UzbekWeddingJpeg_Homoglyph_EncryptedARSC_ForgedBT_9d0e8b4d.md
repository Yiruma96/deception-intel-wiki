# [sample] Android 2026-12 乌兹别克婚礼照假扩展名 APK `Tօ ’ ʏdan arxivi(10).jpeg`（同形字伪装 + 加密 ARSC + 异常 DEX 路径实样）

* **攻击类型**：高危权限诱导 · 跨文字同形伪装（假 `.jpeg` 扩展名）+ 运行期解密 Play Protect 阻断弹窗 + 通知监听与短信 OTP 窃取
* **活跃时间与地区**：首次捕获日期 `2026-12-06` · 中亚乌兹别克语社交场景（`Tօ ’ ʏdan arxivi(10).jpeg`，意为“婚礼归档照片”）
* **涉事软件与样本**：
  * **伪装应用与包名**：桌面显示名 `Tօ ’ ʏdan arxivi(10).jpeg`（混入亚美尼亚字母 `օ` [U+0585] 与拉丁小型大写字母 `ʏ` [U+028F]；ARSC 含 `hidden_app_name = Chrome` 换标）；包名 `me.use.sharp`（`targetSdk=34`）
  * **恶意家族与原始文件**：`Uzbek-EncryptedARSC-BankSpy`；原始交付文件 `toydan10_stage2_evangelion_9d0e8b4d5c78.apk`（`461,502` 字节）
  * **签名证书**：核心档案记录其篡改泄露 AOSP 测试钥主体为伪系统蓝牙服务名 `CN=com.android.bluetooth.services, E=android@android.com`
  * **高危权限与组件**：核心档案记录声明 32 项权限（`notif=1`）；落盘 Manifest 确定性核验命中 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`BROADCAST_SMS` 及 `BIND_NOTIFICATION_LISTENER_SERVICE`（未声明 `BIND_ACCESSIBILITY_SERVICE` 或 `AccessibilityService` 组件）
  * **SHA-256**：`9d0e8b4d5c78da434891a73ee887f08688245e6d92ba6d8cf8204b6e6e8f5381`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Uzbek-EncryptedARSC-BankSpy_9d0e8b4d5c78_9d0e8b4d5c78da434891a73ee887f08688245e6d92ba6d8cf8204b6e6e8f5381.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Uzbek-EncryptedARSC-BankSpy_9d0e8b4d5c78da43.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（聊天软件投递“婚礼照片归档”诱饵）

* **行为序列与强迫交互**：
  1. 攻击者在 Telegram 或 WhatsApp 等即时通讯工具中，向中亚目标用户发送伪装成“婚礼照片归档”的恶意 APK 安装包。
  2. 为迷惑受害者及规避关键词检测，安装包名称故意以 `.jpeg` 结尾（`Tօ ’ ʏdan arxivi(10).jpeg`），并混入亚美尼亚字母 `օ`（U+0585）与拉丁小型大写字母 `ʏ`（U+028F）。
* **真实诱骗原话 / 界面文案**：

> **【样本伪装文件 / 应用名称】**
> * `"Tօ ’ ʏdan arxivi(10).jpeg"`（乌兹别克语，意为“婚礼归档照片(10).jpeg”）

#### 阶段 2：诱导进入与安装侧载（伪装照片打开后切换隐藏身份）

* **行为序列与强迫交互**：
  1. 受害者误信文件为婚礼照片归档并完成安装（`me.use.sharp`，`targetSdk=34`）。
  2. 核心档案分析显示，样本在 ARSC 中预置 `hidden_app_name = Chrome`，在获权或后续运行期切换隐藏标识以伪装为浏览器或常规系统组件。
* **真实诱骗原话 / 界面文案**：原文未披露安装引导阶段的具体对话文案。

#### 阶段 3：端内强迫交互与权限授权（通知使用权/敏感运行时权限诱导 + 假 Play Protect 防卸载阻断）

* **行为序列与强迫交互**：
  1. 样本本身未声明无障碍服务组件（无 `BIND_ACCESSIBILITY_SERVICE`），而是转向诱导用户授予「通知使用权（`BIND_NOTIFICATION_LISTENER_SERVICE`）」及短信等高敏运行时权限组合（在同类“假冒浏览器/Play 服务更新 + 通知使用权”行为序列中，常先通过高仿商店/安全页引导，再跳转至系统「Notification access」页或连续弹出运行时权限框并辅以警告提示要求完成设置）。
  2. 核心档案指出，样本在 ARSC 资源中将诱骗文案本身加密存储（如 `protect_brand = '*lue*77m_yTP0YW...'`、`protect_button`、`protect_button_deleting`、`protect_desc_deleting`），运行期解密后渲染伪造的 Google Play Protect 删除/防护提示弹窗，以此阻挠受害者卸载或撤权。
* **真实诱骗原话 / 界面文案**：

> **【样本 ARSC 密文化诱导键名特征】**
> * `protect_brand = '*lue*77m_yTP0YW...'`、`protect_button`、`protect_button_deleting`、`protect_desc_deleting`（核心档案记录其运行期解密后渲染伪造 Google Play Protect 防护与删应用阻断弹窗）
>
> **【同类话术与通知使用权诱导参照界面文案（图 1–2）】**
> * `"In order for the latest version of Play Store to work, you will need to enable accessibility. Please follow the steps below:"`（为使最新版 Play Store 正常运行，您需要启用无障碍功能。请按以下步骤操作：）
> * `"Allow Antivirus Security to access your contacts?"` / `"Warn: Please open this necessary access."`（允许 Antivirus Security 访问您的通讯录？ / 警告：请开启此必要访问权限。）

![阶段 3 实景（同类话术参照）：伪造 Google Play 服务更新四步引导页，诱导点击 GO TO SETTINGS](../../../../assets/samples/android/fb61404d33ac_emu_step1.png)

![阶段 3 实景（同类通知使用权行为序列参照）：依次诱导授予联系人与通话等运行时权限，并在受阻后反复弹出警告框引导进入系统 Notification access（通知使用权）页面](../../../../assets/samples/android/162ee177dea9_utg_storyboard.png)

#### 阶段 4：窃密、盗刷与收割（通知与短信 OTP 静默窃取）

* **行为序列与强迫交互**：
  1. 在获得通知监听权限（`BIND_NOTIFICATION_LISTENER_SERVICE`）与短信权限（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`BROADCAST_SMS`）后，恶意程序持续在后台截取银行或账号验证短信与推送通知中的一次性验证码（OTP）。
  2. 同时利用解密渲染的假 Play Protect 阻断界面阻止用户删除应用，维持长期窃密与银行凭据收割。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨文字同形异义字与扩展名欺骗**：应用名称 `Tօ ’ ʏdan arxivi(10).jpeg` 同时利用视觉近似的 `.jpeg` 假图片后缀以及亚美尼亚字母 `օ`（U+0585）、拉丁小型大写字母 `ʏ`（U+028F）混合编码，对抗肉眼识别与纯 ASCII/拉丁字符关键词匹配。
* **异常 DEX 路径条目伪造**：落盘 APK（`461,502` 字节，无商业加壳特征 `packer_hits` 为空）经字节结构检查包含 4 个 DEX 条目（`dex_count=4`），且存在 `META-INF/classes.dex`、`//classes.dex` 等异常路径条目，通过构造非标准 ZIP 路径规避常规固定路径 DEX 解析器。
* **ARSC 诱导文本逐包密文化与换标字段**：核心档案对比同日变种 `a3924626`（密钥前缀 `_torve~1yw_`）与本样本 `9d0e8b4d`（密钥前缀 `*lue*77m_`），记录其对 `protect_brand`、`protect_button`、`protect_button_deleting`、`protect_desc_deleting` 实施逐包换钥加密，并预置 `hidden_app_name = Chrome`，专门反制静态扫描 ARSC 明文“Google Play Protect”的规则；证书主体亦在档案中记录为伪造的 `CN=com.android.bluetooth.services, E=android@android.com`。
* **权限面与组件实证**：Manifest 明文声明 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`BROADCAST_SMS` 及 `BIND_NOTIFICATION_LISTENER_SERVICE`，字符串仅见 `AccessibilityNodeInfo` 及泛化 `login`/`webview` 字样，无 `BIND_ACCESSIBILITY_SERVICE` 或 `AccessibilityService` 组件注册。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无（本篇为本地在野捕获单包实样逆向分析档案，关联背景事件：`[事件] BankBot-YNRK仿冒数字身份核验覆盖层诱开无障碍并输入银行凭据`）
* **真实下载样本**：
  * 情报来源：`live_malwarebazaar`（首次捕获日期 `2026-12-06`）
  * 完整 SHA-256：`9d0e8b4d5c78da434891a73ee887f08688245e6d92ba6d8cf8204b6e6e8f5381`
  * 本地 `样本总库_All_Samples` 路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Uzbek-EncryptedARSC-BankSpy_9d0e8b4d5c78_9d0e8b4d5c78da434891a73ee887f08688245e6d92ba6d8cf8204b6e6e8f5381.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Uzbek-EncryptedARSC-BankSpy_9d0e8b4d5c78da43.apk`
