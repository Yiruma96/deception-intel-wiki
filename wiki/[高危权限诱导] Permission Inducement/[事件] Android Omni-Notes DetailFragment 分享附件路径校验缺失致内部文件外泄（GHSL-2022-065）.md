# [事件] Android Omni-Notes DetailFragment 分享附件路径校验缺失致内部文件外泄（GHSL-2022-065）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2 Omni-Notes 分享附件路径校验缺失窃取内部私有文件  
> **漏洞/事件标识**：`CVE-2023-33188` ｜ **公开日期**：2023-06-14 ｜ **采集批次**：`Hop 224A`（`v8.9.0`）

## 1. 核心机制与权限边界绕过分析
Omni-Notes Android 应用（`6.1.0`）的 `DetailFragment.handleIntents()` 与 `StorageHelper.java` 在处理外部 `ACTION_SEND` / `ACTION_SEND_MULTIPLE` 分享附件时未校验源路径，使同机恶意应用可迫使 Omni-Notes 将其内部存储私有文件复制至外置存储目录并被窃取。

## 2. 界面诱骗与交互利用面（§0）
利用笔记类应用默认接收全机分享的便利入口，在无任何导出授权提示下诱发目标应用自行泄露加密前私有笔记与账号配置。

## 3. 端侧行为序列
1. 本地恶意应用构造指向 Omni-Notes 私有目录的 `ACTION_SEND` 附件 Intent 并投递至 `DetailFragment`。
2. `StorageHelper.java` 跳过源路径合法性检查，将内部私有文件直接拷贝至外部存储附件目录。
3. 恶意应用读取外置目录副本，窃取用户私密笔记（含备忘密码、助记词等高敏内容）。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 静默沙盒越界窃密；专盯用户习惯存放银行卡/助记词备忘的笔记类 App。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 在 `StorageHelper` 导入外部分享附件前严格校验 URI 规范路径不得落在自身内部私有存储内。 |
| **HSDR（端侧检测响应）** | 审计由第三方应用拉起笔记 App 分享流程后立刻出现内部私有文件被复制至外置存储的异常事件。 |
| **page-tagger（界面识别）** | 对伪装“笔记备份/文档整理”且诱导开启文件访问权限的应用进行风险提示。 |
| **3B Agent（端侧智能体）** | 拦截指向目标应用自身私有沙盒目录的 `ACTION_SEND` 附件拷贝操作并告警。 |

## 6. 一手来源与溯源证据
- [GitHub Security Lab GHSL-2022-065 — CVE-2023-33188 (Insufficient Path Validation in Omni-Notes Android App)](https://securitylab.github.com/advisories/GHSL-2022-065_Omni-Notes/)
