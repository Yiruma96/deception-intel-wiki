# [sample] Mamont（e8295e6c）：SDK 34 极简 12 权限零无障碍伪装照片文件 `Foto(13).` 窃密样本

* **攻击类型**：Android 高危权限诱导与银行木马 · 零无障碍权限收敛 + 通知监听与默认短信角色劫持
* **活跃时间与地区**：2025–2026 年 · 地区与具体感染规模未披露（面向 Android 8.0–14 系统用户，重点针对私信文件传阅场景）
* **涉事软件与样本**：伪装应用名 `Foto(13).` · 包名 `com.example.application`（沿用 Android Studio 默认模板包名） · 恶意家族 `Mamont` · 签名证书 `Common Name: akodpofkkaiidoapodjjajdomsls, Organizational Unit: akodpofkkaiidoapodjjajdomsls, Organization: akodpofkkaiidoapo` · SDK 范围 `minSdk=26 -> targetSdk=34`（共声明 `12` 项权限，零无障碍） · APK SHA-256 `e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd`（`8,935,707` 字节） · 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Mamont_e8295e6cfc8f_e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Mamont_e8295e6cfc8fbc9d.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：私信照片文件伪装诱导侧载

* **行为序列与强迫交互**：
  1. 攻击者将木马应用名称伪装为社交软件私信中极易引发用户好奇点击的照片文件格式 `'Foto(13).'`，打包时甚至未修改 Android Studio 默认模板包名 `com.example.application`，并使用随机键盘字符签名证书（`CN=akodpofkkaiidoapodjjajdomsls`）快速批量生成变种投放。
  2. 目标用户下载并侧载安装该 APK 后，应用依托 Android 14（`targetSdk=34`）仅声明 `12` 项权限，彻底放弃申请易触发系统「受限设置（Restricted Settings）」拦截的无障碍服务（`BIND_ACCESSIBILITY_SERVICE`）。
* **真实诱骗原话 / 界面文案**：

> **【应用安装显示名称（社交文件诱饵）】**
> * `"Foto(13)."`（伪装为 13 张照片压缩包/图片文件，诱导用户误以为打开后可查看照片）

#### 阶段 2：规避无障碍拦截，引导开启通知监听与默认短信角色

* **行为序列与强迫交互**：
  1. 传统银行木马高度依赖无障碍权限执行界面劫持与自动点击，而在 Android 13/14 上侧载应用请求无障碍服务会遭遇系统强阻断；本样本转而收敛权限面，通过 `notif_listener_jump` 引导用户开启系统「通知使用权（NotificationListener）」，并结合 `default_sms_change` 弹窗请求切换为系统「默认短信应用」。
  2. 一旦用户为了“查看照片”或完成初始化而授权上述两项系统级高危能力，木马即可绕开无障碍风控体系直接读取通知栏弹窗与短信收件箱。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体应用内对话框原话（本地离线解压因压缩方法受限未能完整展开资源/清单原文）。

#### 阶段 3：银行短信验证码与通知栏 OTP 收割

* **行为序列与强迫交互**：
  1. 取得通知监听与默认短信角色后，样本在后台静默截留银行交易验证码、登录一次性口令（OTP）及即时通讯通知消息，用于支撑上游攻击者的账户接管与资金盗转。
  2. 在已分析的 DEX 特征记录中，仍残留 `a11y_find_by_id`、`a11y_find_by_text`、`keyguard_pin_check`、`type_accessibility_overlay` 等家族历史通用代码或特征标记，但本变种在入口权限策略上已全面转向零无障碍轻量级窃密路线。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **APK 容器与双 DEX 结构**：
  * 本地实测 APK 体积 `8,935,707` 字节（约 `8.9 MB`），ZIP 容器内含 `162` 个条目，包含双 DEX 文件（`classes.dex` 与 `classes2.dex`），无原生 `.so` 动态库及 HTML 前端资产。
  * 本地静态工具在常规解包阶段遇到非常规压缩条目报错（`That compression method is not supported`），属于常见 APK 伪加密/非标准压缩对抗手法，导致部分清单与资源条目无法直接用标准 unzip 展开。
* **权限收敛与签名特征**：
  * 包名直接保留默认模板 `com.example.application`；签名证书信息为随机字母串 `Common Name: akodpofkkaiidoapodjjajdomsls`、`Organizational Unit: akodpofkkaiidoapodjjajdomsls`、`Organization: akodpofkkaiidoapo`。
  * 目标版本适配 `minSdk=26 -> targetSdk=34`，总计仅声明 `12` 项权限且不含无障碍权限（`PERM_NO_A11Y`）；DEX 静态特征命中记录包含 `notif_listener_jump`、`default_sms_change`，并保留有 `a11y_find_by_id`、`a11y_find_by_text`、`keyguard_pin_check`、`type_accessibility_overlay` 历史特征引用。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部权威网页报告（本案基于在野捕获样本本地静态逆向与档案核验归档）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar`（MalwareBazaar 在野捕获 Android 样本）
  * APK SHA-256：`e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd`
  * 本地样本总库路径：
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Mamont_e8295e6cfc8f_e8295e6cfc8fbc9da75061318d44bf311a6f7b044b2335b10ab585024db562bd.zip`
    * `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Mamont_e8295e6cfc8fbc9d.apk`
