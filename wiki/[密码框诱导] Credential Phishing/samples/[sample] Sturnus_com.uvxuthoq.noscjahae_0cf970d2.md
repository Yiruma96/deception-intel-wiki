---
sha256: 0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d
family: "Sturnus"
package: "com.uvxuthoq.noscjahae"
app_name: "Preemix Box"
track: 密码框诱导
source: MalwareBazaar / ThreatFabric
first_seen: "2025-10"
analyzed_at: 2026-12-06
analysis_depth: deep_manual
ui_self_check: "受害者安装伪装为 Preemix Box 且签名冒充 Google Chrome 的 Sturnus 木马后，先被假应用更新页（overlay.html）诱导开启无障碍/设备管理器/通知监听，随后在打开银行 App 时遭 HTML 登录覆盖层窃密，后台转账时被全屏假「Android System Update」黑屏页（black.html）遮挡视线。"
local_sample_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\unpacked\\0cf970d2ee94c444\\0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d.apk"
local_archive_path: "c:\\my_huawei\\端安全检测智能体\\诱骗类调研wiki\\corpus\\samples\\raw\\0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d.zip"
sample_on_disk: true
---

# [深度样本剖析] Sturnus / Preemix Box（`com.uvxuthoq.noscjahae` · `0cf970d2ee94` · 假系统更新黑屏页 × 三重特权服务 × HTML 覆盖层实证）

> **本地落盘样本路径（已持久化到本机磁盘，可供后续深度逆向复查）**：
> - 样本文件：[0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d.apk](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/unpacked/0cf970d2ee94c444/0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d.apk) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\unpacked\0cf970d2ee94c444\0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d.apk`)
> - 加密归档包：[0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d.zip](file:///C:/my_huawei/%E7%AB%AF%E5%AE%89%E5%85%A8%E6%A3%80%E6%B5%8B%E6%99%BA%E8%83%BD%E4%BD%93/%E8%AF%B1%E9%AA%97%E7%B1%BB%E8%B0%83%E7%A0%94wiki/corpus/samples/raw/0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d.zip) (`c:\my_huawei\端安全检测智能体\诱骗类调研wiki\corpus\samples\raw\0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d.zip`，密码 `infected`)

> **§4.4 界面诱骗一句话自检**：受害者安装伪装为 `Preemix Box`、证书主题公然冒充 `Google Chrome / Google Inc.` 的 `Sturnus` APK（`targetSdk=35`）后，应用先借内置 `assets/overlay.html`（`"PreemixBox is updating"`）掩护权限接管，继而在目标银行前台弹出 HTML 伪造密码框并经无障碍直读 WhatsApp/Telegram/Signal 明文，最后在后台盗刷时覆盖 `assets/black.html` 假安卓系统更新黑屏页防止用户关闭手机。

## 一、基础身份与签名伪装特征（2025–2026 标杆样本）

| 维度 | 实测逆向提取结果 | 安全研判 |
| :--- | :--- | :--- |
| **SHA-256** | `0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d`（[MalwareBazaar](https://bazaar.abuse.ch/sample/0cf970d2ee94c44408ab6cbcaabfee468ac202346b9980f240c2feb9f6eb246d/)） | ThreatFabric 披露的 `TrojanSpy.AndroidOS.STURNUS.A` 同源在野包 |
| **包名 / 显示名** | `com.uvxuthoq.noscjahae` / `Preemix Box`（`minSdk=26` / `targetSdk=35`） | 适配 Android 15；内部恶意组件包名统一伪装为 **`com.chrome.wupdater.*`** |
| **伪造签名证书** | `CN=Google Chrome, OU=Google, O=Google Inc, L=Mountain View, ST=California, C=US`（签发时间 `2025-10-14`） | 典型自签证书冒充大厂主题，诱导人工/粗粒度审核误判 |
| **三重特权服务同时注册** | ① `AccessibilityService`：`com.chrome.wupdater.acsb.accs`；② `DeviceAdminReceiver`：`com.chrome.wupdater.rcvs.dar`；③ `NotificationListenerService`：`com.chrome.wupdater.srcv.ntfy` | 集齐无障碍控屏 + 防卸载锁机改密 + 通知栏 OTP 拦截三件套 |
| **内置原生工具与支付保护检测** | `libbash.so`、`libxxd.so`；DEX 目标检测命中 **`com.coloros.securepay`**（OPPO ColorOS 安全支付防护） | 主动探查国产 OEM 支付保护环境 |

## 二、实测逐字诱骗话术原话（提取自 `assets/overlay.html` 与 `assets/black.html`）

本样本在 `assets/` 目录内置了两套高拟真 HTML5 遮罩页面（配合 Bootstrap + Font Awesome + 动画进度条），分别服务于**入场掩护**与**盗刷黑屏**：

1. **假应用更新遮罩页（`assets/overlay.html`，15,589 字节，白底圆角卡片 + 呼吸动效进度条）**：
   > - 页面标题：`<title>PreemixBox is updating</title>`
   > - 主标题与进度：`PreemixBox is updating` — `Please wait while we install the latest version` — `Preparing update 0%`
   > - 伪造更新日志：`What's New: Enhanced security features / Improved performance and stability / New privacy controls / Bug fixes and optimizations`
   > - **防中断恐吓提示**：`⚠ Please don't close this window during the update process`
2. **全屏假“安卓系统更新”黑屏遮挡页（`assets/black.html`，13,760 字节，纯黑 `#000000` 背景 + Android 机器人图标 + 动态进度条）**：
   > - 页面标题：`<title>Android System Update</title>`
   > - 正文原话：`Android System Update` — `Installing system update...` — `Verifying system files 0%` — `System update • Security patches`
   > - **阻断关机恐吓原话**：`Do not turn off your device`
   - **欺骗意图**：当远端团伙经无障碍/VNC 在后台执行银行转账或修改安全设置时，全屏顶置此假系统更新页面，用 `"Do not turn off your device"` 威慑受害者不敢重启手机或强制杀进程，为后台盗刷争取数分钟操作窗口。

## 三、DEX 实测 13 项高危交互 API 与四阶段攻击链

实测在 DEX 中同时命中 **13 项**端侧劫持与窃密 API：`dispatchGesture`、`performGlobalAction`、`findAccessibilityNodeInfosByViewId`、`findAccessibilityNodeInfosByText`、`getRootInActiveWindow`、`lockNow`、`resetPassword`、`KeyguardManager`、`BiometricManager`、`createScreenCaptureIntent`、`createVirtualDisplay`、`ACTION_CHANGE_DEFAULT`（默认短信变更）、`WebView.addJavascriptInterface`。

1. **伪装应用侧载与假更新拖延**：用户安装 `Preemix Box` 后看到 `overlay.html` 更新界面，在“增强安全特性、请勿关闭”话术下被引导依次授予无障碍、通知监听与设备管理员权限（`accessibility_service_description` 仅极简填写 `"App"` 规避文本审视）。
2. **WebView HTML 银行密码框覆盖层**：检测到目标欧洲银行 App 切至前台，即拉起本地/云控 HTML 覆盖层（通过 `addJavascriptInterface` 回传账号、密码、PIN 与卡片信息），同时用 `BiometricManager` / `KeyguardManager` 辅助窃取锁屏口令。
3. **无障碍直读端到端加密聊天明文**：利用 `getRootInActiveWindow` 绕过 WhatsApp、Telegram、Signal 的传输层加密，直接在 UI 树层实时抄录聊天明文与银行回访验证码。
4. **全屏假系统更新黑屏掩护同机盗刷**：通过 `MediaProjection + VirtualDisplay` 建立隐藏远程操作界面，并在用户前台顶置 `black.html`（`"Android System Update... Do not turn off your device"`）完成资金划转；如用户试图卸载则由 `DeviceAdminReceiver` 与无障碍联手拦截。

## 四、端侧检测智能体落地判据与防误报红线

- **假系统更新全屏覆盖强判据（`page-tagger` + 窗口归属校验）**：任何**非系统 OTA 包名**（如 `com.uvxuthoq.noscjahae`）通过 `WebView` 全屏渲染含 `"Android System Update"` + `"Installing system update"` + `"Do not turn off your device"` + 进度条的纯黑遮罩页，属于 **100% 恶意黑屏掩护特征**，零误报（真实 Android 系统 OTA 绝不由随机三方包名在普通 WebView 内渲染）。
- **伪大厂自签证书 + 极简无障碍描述（SG 静态锚点）**：证书 `O=Google Inc / CN=Google Chrome` 但公钥指纹非官方 Google 签名、同时挂载无障碍 + 设备管理器 + 通知监听三大服务，静态与运行期均可直接高置信拦截。
