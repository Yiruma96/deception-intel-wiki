# [事件] Android WordPress导出EditPostActivity反射Intent越权读写非导出FileProvider（GHSL-2022-046）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2 导出 Activity Intent 反射越权读写外置存储  
> **漏洞/事件标识**：`GHSL-2022-046` ｜ **公开日期**：2022-08-12 ｜ **采集批次**：`Hop 223A`（`v8.8.5`）

## 1. 核心机制与权限边界绕过分析
WordPress for Android（`< 20.1.1`）导出的 `EditPostActivity` 在 `saveResult()` 中将收到的外部 Intent 原样通过 `setResult` 返回调用方；本地零权限恶意应用可在 Intent 中附带 `FLAG_GRANT_READ_URI_PERMISSION | FLAG_GRANT_WRITE_URI_PERMISSION` 并指向 WordPress 声明的 `FileProvider`（映射整个 `<external-path path="."/>`），从而将 WordPress 作为混淆代理免弹窗读写设备外置存储全量文件。

## 2. 界面诱骗与交互利用面（§0）
零权限恶意应用规避系统存储权限申请弹窗，在后台通过 `startActivityForResult` 调用已获存储权限的 WordPress `EditPostActivity`，瞬时反射获取外置存储读写句柄。

## 3. 端侧行为序列
1. 零权限恶意应用不声明存储权限以降低安装戒心，构造指向 `org.wordpress.android.ui.posts.EditPostActivity` 的 Intent。
2. 在 Intent 上附加 `FLAG_GRANT_READ_URI_PERMISSION | FLAG_GRANT_WRITE_URI_PERMISSION` 并指向 WordPress `FileProvider` 外置存储 URI。
3. `EditPostActivity.saveResult()` 原样反射该 Intent 返回给调用方，攻击者免弹窗获得设备外置存储完整读写权限。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 零权限免弹窗横向提权；常包装为“零权限隐私相册/极简笔记”，暗中借主流内容应用反射获取全盘外置存储读写权。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 禁止在 `setResult()` 中原样复用外部传入的 `getIntent()`，应创建全新结果 Intent 并显式剥离 URI 授权标志。 |
| **HSDR（端侧检测响应）** | 监控零存储权限应用通过 `startActivityForResult` 从其他应用 `FileProvider` 意外获得外置存储读写 URI 授权。 |
| **page-tagger（界面识别）** | 对宣称“零权限运行”的非商店工具诱导页增加侧载与跨应用代理风险提示。 |
| **3B Agent（端侧智能体）** | 发现零权限应用在未触发系统存储弹窗的情况下批量读写外置存储敏感文件，立即阻断并溯源代理宿主。 |

## 6. 一手来源与溯源证据
- [GitHub Security Lab GHSL-2022-046 — Arbitrary Intent in WordPress for Android Leads to Read and Write Access](https://securitylab.github.com/advisories/GHSL-2022-046_WordPress_for_Android/)
