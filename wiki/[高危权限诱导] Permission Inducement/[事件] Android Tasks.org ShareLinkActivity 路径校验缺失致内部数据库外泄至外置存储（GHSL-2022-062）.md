# [事件] Android Tasks.org ShareLinkActivity 路径校验缺失致内部数据库外泄至外置存储（GHSL-2022-062）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2 Tasks.org 分享入口路径校验缺失窃取内部数据库  
> **漏洞/事件标识**：`CVE-2022-39349` ｜ **公开日期**：2022-11-03 ｜ **采集批次**：`Hop 224A`（`v8.9.0`）

## 1. 核心机制与权限边界绕过分析
Tasks.org Android 应用（`< 12.7.1` / `< 13.0.1`）导出的 `ShareLinkActivity.kt` 在处理第三方发来的 `ACTION_SEND` 分享 Intent 时未校验 `EXTRA_STREAM` 路径，攻击者传入 `file:///data/data/org.tasks/databases/database` 或 `shared_prefs` 即可迫使应用将内部私有数据库与偏好文件复制到外置存储 `/sdcard/Android/data/org.tasks/files/attachments/` 供同机应用读取。

## 2. 界面诱骗与交互利用面（§0）
绕过 Android 应用沙盒隔离与文件导出确认弹窗，零交互迫使目标待办应用主动将私密日程与备忘数据库“搬运”到外置存储供恶意应用窃取。

## 3. 端侧行为序列
1. 本地恶意应用构造 `ACTION_SEND` Intent，将 `EXTRA_STREAM` 设为 `file:///data/data/org.tasks/databases/database` 发送给 `ShareLinkActivity`。
2. Tasks.org 未校验 URI 归属目录，直接将自身内部私密数据库复制至外置附件目录。
3. 恶意应用随即从外置目录读取完整明文待办与私密备忘数据。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 静默跨应用沙盒搬运；常潜伏于具有外置存储读取权限的伪装清理/文件助手应用中。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 在处理外部 `ACTION_SEND` 的 `EXTRA_STREAM` 时强制拒绝指向自身 `/data/data/<pkg>` 私有目录的 `file://` URI。 |
| **HSDR（端侧检测响应）** | 监控第三方应用向待办/笔记类 App 发送指向目标自身 `databases/` 或 `shared_prefs/` 路径的分享 Intent。 |
| **page-tagger（界面识别）** | 对申请读取外置存储且高频唤起其他应用分享接口的伪装清理工具进行风险标记。 |
| **3B Agent（端侧智能体）** | 发现外部 Intent 触发应用将自身 `databases/` 文件复制至外置存储目录时立即阻断。 |

## 6. 一手来源与溯源证据
- [GitHub Security Lab GHSL-2022-062 — CVE-2022-39349 (Arbitrary File Read in Tasks.org Android App)](https://securitylab.github.com/advisories/GHSL-2022-062_Tasks_org/)
