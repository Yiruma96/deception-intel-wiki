# [事件] Android OwnCloud导出FileContentProvider与Intent路径穿越窃取私有配置（GHSL-2022-059）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2 导出 FileContentProvider 越权读取私有配置  
> **漏洞/事件标识**：`CVE-2023-24804` ｜ **公开日期**：2023-02-07 ｜ **采集批次**：`Hop 222A`（`v8.8.0`）

## 1. 核心机制与权限边界绕过分析
OwnCloud Android 应用将 `FileContentProvider` 声明为 `android:exported="true"` 且在处理 `ACTION_SEND` 的 `EXTRA_STREAM` 时允许通过 `file:///data/user/0/.../cache/../shared_prefs/...` 路径穿越读取并上传应用私有内部配置文件，使本地低权限应用免弹窗越权窃取云盘凭据与数据。

## 2. 界面诱骗与交互利用面（§0）
本地零权限恶意应用可在后台静默发起跨进程 `ACTION_SEND` 或直接查询导出 Provider，绕过文件共享确认弹窗将私有配置上传至攻击者网盘空间。

## 3. 端侧行为序列
1. 本地低权限恶意应用向 OwnCloud 发起携带路径穿越 `file://` URI 的 `ACTION_SEND` Intent 或查询导出 `FileContentProvider`。
2. OwnCloud 未校验 `EXTRA_STREAM` 是否指向自身私有数据目录，直接读取 `shared_prefs` 等敏感文件。
3. 绕过用户文件选择与权限确认，将应用内部敏感配置外泄。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 零权限静默窃密；常与“文档同步助手”类伪装应用联动，无需申请任何文件读取权限即可横向收割网盘配置。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 关闭非必要 `ContentProvider` 导出属性，并在处理外部 `EXTRA_STREAM` 时拒绝指向自身 `/data/user/0/<pkg>` 私有目录的 URI。 |
| **HSDR（端侧检测响应）** | 监控第三方应用向云盘/办公 App 投递包含 `../` 或 `file:///data/user/` 的 `ACTION_SEND` Intent。 |
| **page-tagger（界面识别）** | 对伪装“云盘极速备份/文档同步”却无正当业务说明的第三方工具页进行风险提示。 |
| **3B Agent（端侧智能体）** | 检测到跨进程分享 Intent 试图读取接收方自身 `shared_prefs` 目录文件时，立即阻断传输。 |

## 6. 一手来源与溯源证据
- [GitHub Security Lab GHSL-2022-059 — CVE-2023-24804 (Exported FileContentProvider & Private File Exfiltration in OwnCloud Android)](https://securitylab.github.com/advisories/GHSL-2022-059_GHSL-2022-060_Owncloud_Android_app/)
