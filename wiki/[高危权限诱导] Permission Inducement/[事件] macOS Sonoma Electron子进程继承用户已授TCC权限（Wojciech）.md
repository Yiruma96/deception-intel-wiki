# [事件] macOS Sonoma Electron子进程继承用户已授TCC权限（Wojciech）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：macOS ｜ **细分缺口**：M1 macOS Sonoma Electron 子进程继承用户已授 TCC 权限（electroniz3r）  
> **漏洞/事件标识**：`Wojciech Reguła — electroniz3r / TCC Inheritance` ｜ **公开日期**：2024-01-23 ｜ **采集批次**：`Hop 231B`（`v9.2.5`）

## 1. 核心机制与权限边界绕过分析
Wojciech Reguła（DEF CON 31 / Objective By the Sea）揭示 macOS Sonoma 中 TCC 权限继承差异：系统私有权限声明不会传递给子进程，但用户手动点击“好/允许”授予应用（如 Teams 等 Electron 办公客户端）的 TCC 权限可被其派生子进程继承；攻击者借调试参数或未加固 Electron 入口触发宿主派生恶意进程，免弹窗继承摄像头、麦克风与屏幕录制权限。

## 2. 界面诱骗与交互利用面（§0）
复用用户此前对日常办公/通讯类 Electron 客户端的合法 TCC 授权，子进程继承权限时完全不再弹出系统隐私提示框。

## 3. 端侧行为序列
1. 本地低权限载荷定位终端已获音视频、录屏或文件夹 TCC 授权的 Electron 桌面客户端。
2. 利用未禁用调试参数或可注入的旧版 Electron 运行时让目标客户端派生受控子进程。
3. 子进程在零新增系统 TCC 弹窗的情况下直接继承宿主已获批的隐私权限。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 全程依赖用户此前授予合法会议/聊天软件的信任背书，无任何异常界面弹窗提示。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | Electron 应用发布构建必须启用熔断开关禁用调试参数并开启硬化运行时，防止外部参数触发任意脚本执行。 |
| **HSDR（端侧检测响应）** | 在 Endpoint Security 中监控 Electron 桌面应用携带异常调试启动参数或派生非常规高敏子进程的行为。 |
| **page-tagger（界面识别）** | 拦截诱导用户安装非官方渠道或降级版本桌面办公客户端的下载页面。 |
| **3B Agent（端侧智能体）** | 检测到 Electron 办公应用被异常外部进程以调试标志拉起并派生陌生进程访问隐私资源时立即阻断。 |

## 6. 一手来源与溯源证据
- [Wojciech Reguła (2024-01-23) — ELECTRONizing macOS Privacy (electroniz3r)](https://wojciechregula.blog/post/electroniz3r/)
