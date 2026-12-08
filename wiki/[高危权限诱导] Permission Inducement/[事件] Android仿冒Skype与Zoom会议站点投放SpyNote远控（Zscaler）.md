# [事件] Android仿冒Skype与Zoom会议站点投放SpyNote远控（Zscaler）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A1/A2 仿冒 Skype/Zoom/Google Meet 会议站投放 SpyNote Android RAT  
> **漏洞/事件标识**：`Zscaler ThreatLabz — Online Meeting Lures Dropping SpyNote` ｜ **公开日期**：2024-03-05 ｜ **采集批次**：`Hop 233A`（`v9.3.5`）

## 1. 核心机制与权限边界绕过分析
Zscaler ThreatLabz 披露批量搭建仿冒 Skype、Zoom 与 Google Meet 的线上会议钓鱼站（如 `join-skype[.]info`），根据访问端操作系统精准分流：点击 Android 下载按钮即直接投递 SpyNote RAT APK，诱导用户侧载并开放无障碍等全套远控权限。

## 2. 界面诱骗与交互利用面（§0）
高仿主流视频会议官方下载页与入会自动下载引导，借“立即加入会议”紧迫感绕过用户对商店外 APK 安装的警惕。

## 3. 端侧行为序列
1. 受害者点击会议邀请链接进入仿冒 Skype/Zoom/Google Meet 网页并点击 Android 客户端下载。
2. 页面直接下载恶意 SpyNote APK，诱导用户完成未知来源侧载安装。
3. 恶意应用启动后以会议音频/屏幕适配为由诱导开启无障碍与敏感权限，建立远控会话。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> “您受邀加入加密视频会议，请先下载安装最新 Android 会议客户端并开启必要辅助权限。”

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 禁止通过浏览器直接侧载仿冒知名会议品牌的非官方签名 APK，强制校验官方应用商店来源。 |
| **HSDR（端侧检测响应）** | 监测非官方包名但伪装会议图标的应用在安装后迅速申请无障碍、录屏、通讯录与短信权限。 |
| **page-tagger（界面识别）** | 识别域名与官网不符但高仿 Skype/Zoom/Google Meet 视觉界面的钓鱼下载站。 |
| **3B Agent（端侧智能体）** | 在浏览器尝试下载仿冒主流会议品牌的未知 APK 时直接拦截并引导前往官方商店。 |

## 6. 一手来源与溯源证据
- [Zscaler ThreatLabz (2024-03-05) — RATs Distributed Through Skype, Zoom, & Google Meet Lures](https://www.zscaler.com/blogs/security-research/android-and-windows-rats-distributed-online-meeting-lures)
