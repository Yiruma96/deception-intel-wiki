# [事件] Android Signal官网侧载版ApkUpdatePackageInstallerReceiver零权限Intent重定向窃取解密附件（GHSL-2026-102）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2 侧载更新器与零权限 Intent 重定向窃密  
> **漏洞/事件标识**：`GHSL-2026-102` ｜ **公开日期**：2026-04-03 ｜ **采集批次**：`Hop 221A`（`v8.7.5`）

## 1. 核心机制与权限边界绕过分析
Signal for Android 官网直装版（`>= v7.38.0` 且 `< v8.4.2`，使用自建 `PackageInstaller` 更新通道）在 `AndroidManifest.xml` 中将 `.apkupdate.ApkUpdatePackageInstallerReceiver` 导出且未设置任何权限与来源校验；任何零权限恶意应用均可伪造广播设置 `EXTRA_USER_INITIATED=true` 与嵌套 `Intent.EXTRA_INTENT`（叠加 `FLAG_GRANT_READ_URI_PERMISSION`），借助 `addFlags()` 按位或保留授权标志并借 Signal UID 启动攻击者 Activity，从而免交互读取 Signal 加密数据库中所有已解密照片、视频、文档、语音及未查看的阅后即焚媒体。

## 2. 界面诱骗与交互利用面（§0）
零权限恶意应用无需向用户申请任何存储或无障碍权限（规避高危权限弹窗戒心），甚至可伪装为无害工具落地，在后台向 Signal 侧载更新广播接收器投递畸形 Intent 无感接管全部解密附件。

## 3. 端侧行为序列
1. 零权限恶意应用安装落地，不声明任何敏感存储或无障碍权限以绕过用户与商店审查。
2. 构造显式广播发送至 Signal 官网直装版导出的 `ApkUpdatePackageInstallerReceiver`，将 `signal.user_initiated` 置为 `true` 跳过通知回退路径。
3. 在 `Intent.EXTRA_INTENT` 中塞入指向攻击者 Activity 且携带 `FLAG_GRANT_READ_URI_PERMISSION` 与 `PartProvider` URI 的内层 Intent。
4. Signal 进程以自身 UID 执行 `startActivity` 并保留读取授权标志，攻击者直接读取全部已解密聊天附件与阅后即焚媒体。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 零权限免弹窗越权链路；常以“绿色轻量工具，零敏感权限申请”话术降低用户安装防备，实则横向收割侧载版加密通讯软件附件。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 禁止导出面向 `PackageInstaller` 回调的广播接收器（`android:exported="false"`）或强制校验 `PendingIntent` 来源签名，并在转发内层 Intent 前清除 `FLAG_GRANT_READ_URI_PERMISSION`。 |
| **HSDR（端侧检测响应）** | 监控零权限应用向高敏通讯 App 导出接收器发送包含 `EXTRA_INTENT` 与 `FLAG_GRANT_READ_URI_PERMISSION` 的跨进程广播。 |
| **page-tagger（界面识别）** | 对引导用户从非商店渠道下载独立 APK 更新包或宣称“零权限安全助手”的推广页进行侧载风险提示。 |
| **3B Agent（端侧智能体）** | 检测到零权限第三方应用意外获得加密通讯应用 `ContentProvider` 读授权句柄并批量读取媒体时，立即阻断并告警。 |

## 6. 一手来源与溯源证据
- [GitHub Security Lab GHSL-2026-102 — Unauthorized Exfiltration of Decrypted Attachments in Signal-Android Through Intent Redirection](https://securitylab.github.com/advisories/GHSL-2026-102_Android_SignalApp/)
