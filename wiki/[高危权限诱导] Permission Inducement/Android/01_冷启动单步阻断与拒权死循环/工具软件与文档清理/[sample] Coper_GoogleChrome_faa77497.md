# [sample] Coper 仿冒 Google Chrome 加壳银行木马样本（faa77497）

* **攻击类型**：高危权限诱导 · 仿冒主流浏览器应用的加壳银行木马权限索取
* **活跃时间与地区**：2026-02-03（MalwareBazaar 首次捕获）· 地区信息未披露
* **涉事软件与样本**：伪装应用名 `Google Chrome`；包名 `com.morningriver8`；恶意家族 **Coper**；签名证书 `Common Name: Android Debug, Organizational Unit: Android, Organization: Unknown, Locality: Unknown, State/Province: Unknown, Country: US`；`minSdk=23 -> targetSdk=33`（APK 体积约 `1.18 MB`）；原分析档案记录其申请 41 项权限（含 `FOREGROUND_SERVICE_MEDIA_PROJECTION`、`READ_SMS`、`BROADCAST_SMS`、`CALL_PHONE`、`QUERY_ALL_PACKAGES`、`INSTALL_SHORTCUT` 等）并注册组件 `com.morningriver8.p095d`（无障碍服务）、`p019q`（设备管理器）与 `p068g`（通知监听），静态包体含 1 个 `classes.dex` 及四架构原生库 `libWCNnsN.so`；SHA-256 `faa774978f43368357f553a1e45a2f9465fcfa50c6c09dbf6004304db03bc641`；本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Coper_faa774978f43_faa774978f43368357f553a1e45a2f9465fcfa50c6c09dbf6004304db03bc641.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_faa774978f433683.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：伪装安装与端内短信权限引导

* **行为序列与强迫交互**：
  1. 样本以 `Google Chrome` 为显示名称进行品牌伪装，实际包名为 `com.morningriver8`，并使用 `Android Debug` 默认调试证书签发，与官方浏览器签名完全不符。
  2. 真机/模拟器运行后，在带有 Chrome 图标的变暗背景页面展示短信权限复选框引导界面，向受害者声称需要短信访问权限以启用消息功能，引导点击下方的 `Allow` 按钮。
* **真实诱骗原话 / 界面文案**：

> **【应用内权限引导界面文案（实拍画面）】**
> * `"SMS / Send and receive SMS messages"`（短信 / 发送和接收短信）
> * `"SMS access required for messaging features"`（消息功能需要短信访问权限）

#### 阶段 2：诱导授予高危运行时权限

* **行为序列与强迫交互**：
  1. 用户点击引导界面后，系统弹出运行时权限确认弹窗，以 `Google Chrome` 的名义申请发送和查看短信权限（`SEND_SMS` / `READ_SMS`）。
  2. 根据原样本分析档案，该样本适配 `targetSdk=33`，共声明 41 项权限，除短信收发与广播（`READ_SMS`、`BROADCAST_SMS`）外，还涵盖屏幕投影前台服务（`FOREGROUND_SERVICE_MEDIA_PROJECTION`）、拨打电话（`CALL_PHONE`）、读取已安装应用列表（`QUERY_ALL_PACKAGES`）与创建快捷方式（`INSTALL_SHORTCUT`）。
* **真实诱骗原话 / 界面文案**：

> **【系统运行时权限弹窗文案（实拍画面）】**
> * `"Allow Google Chrome to send and view SMS messages?"`（允许 Google Chrome 发送和查看短信吗？）

![阶段 2 实景（本机实拍）：假冒 Google Chrome 在短信功能引导背景上弹出系统短信运行时权限确认框](../../../../assets/samples/android/faa774978f43_emu_step1.png)

#### 阶段 3：高危系统组件注册与设备控制权限诱导

* **行为序列与强迫交互**：
  1. 原分析档案记录该样本注册了高度混淆短名的高危系统组件，包括 `com.morningriver8.p095d`（无障碍服务）、`p019q`（设备管理器）与 `p068g`（通知监听）。
  2. 样本通过加壳保护隐藏明文逻辑，运行期脱壳后可进一步引导用户跳转系统设置页，激活设备管理器（获取擦除设备数据、修改锁屏密码及防卸载能力）以及无障碍服务和通知监听权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 3 实景（同序列系统机制参照）：Android 系统「Activate device admin app?」设备管理器激活确认与高危权限声明页面参照](../../../../assets/samples/android/0b16d4a64734_utg_storyboard.png)

#### 阶段 4：窃密、短信拦截与远程控制

* **行为序列与强迫交互**：
  1. 在获取短信读取与发送、屏幕投影、通知监听及设备管理器权限后，木马具备拦截短信验证码、监听通知栏信息、捕获屏幕内容及阻止应用被卸载的能力，为后续银行凭据窃取与账户盗刷提供底层支撑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **加壳结构与多架构原生库**：实测 APK 共 19 个条目，仅包含 1 个 `classes.dex`，并携带 `armeabi-v7a`、`x86`、`x86_64`、`arm64-v8a` 四个架构的原生库 `libWCNnsN.so`，包内无 HTML 资产。
* **静态解析对抗**：静态 DEX 扫描敏感行为 API 命中为 0（仅见字符串资源 `a="Google Chrome"`），且归档压缩采用非标准方法导致常规静态清单解析工具报 `'That compression method is not supported'`，需结合动态运行观测权限诱导链路。
* **签名与组件混淆特征**：采用 `CN=Android Debug, OU=Android, O=Unknown, L=Unknown, ST=Unknown, C=US` 默认调试签名；原分析档案记录其无障碍服务、设备管理器与通知监听组件名均采用短混淆命名（`com.morningriver8.p095d`、`p019q`、`p068g`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无新增外部网页分析全文（本档案依据原始 MalwareBazaar `2026-02-03` 捕获记录及本地实体样本分析整理）。
* **真实下载样本**：
  * SHA-256：`faa774978f43368357f553a1e45a2f9465fcfa50c6c09dbf6004304db03bc641`
  * 本地样本总库：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Coper_faa774978f43_faa774978f43368357f553a1e45a2f9465fcfa50c6c09dbf6004304db03bc641.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_faa774978f433683.apk`
