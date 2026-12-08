# [事件] Android分享组件文件流与导出ContentProvider任意私有文件窃取（Oversecured）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2 分享组件 `EXTRA_STREAM` 文件流与弱保护导出 `ContentProvider` 任意私有文件窃取  
> **漏洞/事件标识**：`Oversecured — Theft of Arbitrary Files in Android` ｜ **公开日期**：2022-05-20 ｜ **采集批次**：`Hop 236A`（`v9.5.0`）

## 1. 核心机制与权限边界绕过分析
Oversecured 系统梳理 Android 任意应用私有文件窃取的两类高频权限边界缺口：一是分享入口（如 `ShareActivity`）未过滤外部传入的 `file://` 路径即将其指向的宿主私有配置文件复制到公共存储或外发至聊天；二是导出 `ContentProvider` 在 `openFile()` 中未规范化路径边界，使同机零权限应用直接遍历读取宿主 `shared_prefs` 等敏感凭据。

## 2. 界面诱骗与交互利用面（§0）
借由用户日常使用的“分享文件/发送附件”界面流程或静默内容查询，绕过存储权限弹窗直接窃取目标 App 内部凭据。

## 3. 端侧行为序列
1. 低权限恶意应用向目标宿主的导出分享入口或导出内容提供者传入构造的宿主私有文件路径。
2. 宿主应用以自身权限打开私有配置/数据库文件并将其复制到共享目录或直接返回文件描述符。
3. 恶意应用在零存储或跨应用授权弹窗的情况下直接读取目标应用登录凭据与敏感数据。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 伪装正常文件分享或后台静默调用，用户界面仅见短暂分享转发动作或完全无感知。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 严格校验外部传入的分享 URI 归属并拒绝指向应用私有数据目录的路径；对所有导出 `ContentProvider` 执行规范化目录前缀校验。 |
| **HSDR（端侧检测响应）** | 监测低权限应用向同机金融或通讯应用分享入口传入指向目标私有目录的路径参数。 |
| **page-tagger（界面识别）** | 对诱导将敏感应用文件转发或频繁拉起其他应用分享界面的异常工具应用给出高危提示。 |
| **3B Agent（端侧智能体）** | 阻断跨应用分享 Intent 携带指向接收方自身私有沙箱目录的文件 URI 并拦截异常文件描述符返回。 |

## 6. 一手来源与溯源证据
- [Oversecured (2022-05-20) — Android Security Checklist: Theft of Arbitrary Files](https://oversecured.com/blog/android-security-checklist-theft-of-arbitrary-files)
