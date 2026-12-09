# [sample] Android Octo 仿 Google Play 商店诱导开启无障碍权限实样（SHA-256: 45dbfe5c）

* **攻击类型**：高危权限诱导 · 仿冒官方应用商店诱导开启 Android 无障碍服务（AccessibilityService）与设备管理器权限的银行木马投递/远程控屏（ODF）实样
* **活跃时间与地区**：首次捕获与归档日期 `2023-02-09`（来源：`live_malwarebazaar`）；归属 `Octo`（与 `ExobotCompact / Coper` 同源演进，活跃于拉美至欧洲跨区银行木马攻击链），单个在野样本静态逆向档案未披露独立发案数与涉案金额
* **涉事软件与样本**：
  * **伪装应用名与交付文件名**：桌面/资源名称 `Google Play`（原始交付文件名 `GooglePlay.apk`，样本大小 `540,229` 字节）
  * **包名与恶意家族**：`com.gavetopydw`；恶意家族 `Octo`（`Coper / ExobotCompact` 同源）
  * **签名证书**：泄露的 AOSP 公开测试密钥（签发主体 `android@android.com`）
  * **高危权限与组件**：Manifest 声明 `30` 项权限（原静态摘要记录 `25` 项核心权限并包含无障碍、设备管理器与通知监听三类高危能力），明确命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`
  * **样本 SHA-256**：`45dbfe5c6e12786ec990276f88c3650c2aaa7776a2304813397f193660365413`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Octo_45dbfe5c6e12_45dbfe5c6e12786ec990276f88c3650c2aaa7776a2304813397f193660365413.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_45dbfe5c6e12786e.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒官方商店侧载与后台保活引导

* **行为序列与强迫交互**：
  1. 攻击者将木马包装为名为 `GooglePlay.apk` 的安装包，以“Google Play 核心组件升级”等官方商店更新名义诱导受害者通过侧载方式安装到 Android 设备。
  2. 应用在本地资源表 `ARSC` 中将应用名称映射为 `Google Play`（键名 `a`），并在运行初期请求允许应用始终在后台运行权限，弹出系统级后台运行确认对话框（含 `Deny` / `Allow` 按钮），为后续跨窗持续诱导与后台常驻铺垫条件。
* **真实诱骗原话 / 界面文案**：

> **【包内伪装应用名与运行期系统权限弹窗文案】**
> * `Google Play`（ARSC 资源键 `a` 映射的伪装应用名）
> * `"Enable service / Google Play"`（运行期界面顶部显示的启用服务提示与伪装应用名）
> * `"Let app always run in background? Allowing Google Play to always run in the background may reduce battery life. You can change this later from Settings > Apps & notifications."`（“允许应用始终在后台运行？允许 Google Play 始终在后台运行可能会缩短电池续航时间。您稍后可以在‘设置 > 应用和通知’中更改此设置。”——按钮为 `"Deny"` / `"Allow"`）

![阶段 1 实景（本机实拍）：Google Play 伪装运行期界面弹出“Let app always run in background?”后台运行权限弹窗，顶部显示“Enable service / Google Play”提示](../../../../assets/samples/android/45dbfe5c6e12_emu_step1.png)

#### 阶段 2：跨窗顶部通知压栈与安全恐吓诱导跳转无障碍设置

* **行为序列与强迫交互**：
  1. 应用运行后读取 `ARSC` 资源表中混淆键名 `QCwVHtBxWoPvmg` 存储的安全恐吓诱导文案，以“启用服务以保护设备”的话术将受害者引导至系统「无障碍（Accessibility）」设置列表页面。
  2. 跳转至系统设置页后，恶意应用在页面上方并发叠加顶部通知卡片（Toast / 悬浮引导卡）与弹窗，持续提示“更新/需要关注”，同时阻断用户返回操作。
* **真实诱骗原话 / 界面文案**：

> **【包内 ARSC 混淆键安全恐吓诱导原话与跨窗通知催权参照文案】**
> * `"Enable this service to protect you..."`（“启用此服务以保护您的设备……”——提取自 `ARSC` 资源表混淆键 `QCwVHtBxWoPvmg`）
> * `"Update / Attention required"`（“更新 / 需要关注”——跨窗催权序列中置于系统设置页顶部的引导通知卡片参照文案）

![阶段 2 实景（同序列跨窗催权参照）：系统无障碍列表页顶部叠加“Update / Attention required”白色通知卡片并并发弹出后台运行授权对话框](../../../../assets/samples/android/d079d95e295d_emu_step2.png)

#### 阶段 3：端内强迫授权无障碍、设备管理器与通知监听权限

* **行为序列与强迫交互**：
  1. 受害者在系统无障碍列表中看到名为 `Google Play` 的服务条目，在诱导提示下开启 `BIND_ACCESSIBILITY_SERVICE` 无障碍权限。
  2. 恶意应用同步结合设备管理器（`BIND_DEVICE_ADMIN`）、通知监听与短信读写权限（`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`）及系统设置修改权限（`WRITE_SETTINGS`），建立对设备交互、通知与短信通道的全面控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段除上述 `Enable this service to protect you...` 外的其他独立弹窗文案。

#### 阶段 4：解壳释放核心载荷与黑屏远程控屏窃密

* **行为序列与强迫交互**：
  1. 获权后，一阶段轻量引导壳在运行期解密并释放 `Octo` 核心恶意载荷，实施防撤权驻留，防止用户关闭无障碍或卸载应用。
  2. 木马通过无障碍服务发起黑屏远程控屏（ODF）、按键记录与目标银行应用界面覆盖（Overlay），并利用通知与短信权限截获一次性验证码完成资金窃取。
* **真实诱骗原话 / 界面文案**：原文未披露阶段 4 远程控屏黑屏遮罩或银行覆盖页的具体文字内容。

---

### 真实样本静态逆向与代码对抗特征

* **APK 与 DEX 结构实证**：
  * 落盘 APK 实体大小 `540,229` 字节，静态解析包含 `1` 个未加商用壳的轻量引导 `classes.dex`（`6,224` 字节）；核心恶意业务载荷经加密保护，静态阶段未直接暴露业务 DEX 明文。
* **AndroidManifest 高敏权限与组件声明**：
  * Manifest 明文声明 `30` 项权限与核心组件（原静态摘要记录 `25` 项权限及 `a11y=1 + admin=1 + notif=1` 组合），明确命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`。
* **ARSC 资源混淆与身份伪装特征**：
  * `ARSC` 资源表采用单字母与随机键名隐藏敏感文案：键 `a` 映射为 `"Google Play"`，混淆键 `QCwVHtBxWoPvmg` 映射为 `"Enable this service to protect you..."`。
  * 包名为随机字符 `com.gavetopydw`，签名证书为公开泄露的 AOSP 测试密钥（`android@android.com`），与官方 Google Play 商店包名及谷歌正式签名完全不符。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：本篇为基于在野实样的独立逆向剖析档案，未附带新增外部网页报告；关联主事件档案见 `[[[事件] Coper（Octo ExobotCompact）拉美至欧洲DGA与VNC银行木马]]`。
* **真实下载样本**：
  * **样本来源**：`live_malwarebazaar`（原始交付文件名 `GooglePlay.apk`，首次捕获 `2023-02-09`）
  * **SHA-256**：`45dbfe5c6e12786ec990276f88c3650c2aaa7776a2304813397f193660365413`
  * **本地样本总库归档路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Octo_45dbfe5c6e12_45dbfe5c6e12786ec990276f88c3650c2aaa7776a2304813397f193660365413.zip`
  * **本地样本总库载荷路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_45dbfe5c6e12786e.apk`
