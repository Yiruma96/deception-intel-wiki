# [事件] Android Nextcloud ContentProvider权限控制不足致同机应用越权读取云盘数据（GHSL-2021-1007）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2 云盘 ContentProvider 权限不足越权读取私有数据  
> **漏洞/事件标识**：`CVE-2021-43863` ｜ **公开日期**：2022-02-01 ｜ **采集批次**：`Hop 223A`（`v8.8.5`）

## 1. 核心机制与权限边界绕过分析
Nextcloud Android 客户端（`<= 3.17.0`）的 `FileContentProvider` 与 `DiskLruImageCacheFileProvider` 存在 SQL 注入与权限控制不足缺陷，使同一设备上的本地恶意应用能够绕过权限控制体系，免弹窗读取 Nextcloud 私有数据与缓存图像。

## 2. 界面诱骗与交互利用面（§0）
绕过云盘应用的锁屏密码/生物识别保护界面与系统文件共享确认框，零交互横向窃取企业或个人同步文档缩略图与元数据。

## 3. 端侧行为序列
1. 本地恶意应用定位已安装的 Nextcloud Android 客户端（`<= 3.17.0`）。
2. 直接向权限校验薄弱的 `FileContentProvider` 与 `DiskLruImageCacheFileProvider` 发起查询与文件句柄请求。
3. 绕过权限隔离与界面锁验证，静默读取 Nextcloud 私有数据库记录与缓存媒体文件。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 免弹窗静默横向窃密；常潜伏于伪装办公辅助/PDF 阅读工具中针对企业私有云用户定向收割。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 严格限制内部 `ContentProvider` 仅对同签名或显式 `grantUriPermissions` 路径开放，并全部采用参数化 SQL 查询。 |
| **HSDR（端侧检测响应）** | 监控非系统第三方应用直接查询云盘类应用私有 `ContentProvider` 的高频异常 IPC 调用。 |
| **page-tagger（界面识别）** | 对引导企业员工安装非官方渠道办公辅助插件的页面实施高风险提示。 |
| **3B Agent（端侧智能体）** | 检测到未知本地应用高频访问云盘应用缓存 Provider 并外发图片数据时立即拦截。 |

## 6. 一手来源与溯源证据
- [GitHub Security Lab GHSL-2021-1007 — CVE-2021-43863 (SQL Injection & Insufficient Permission Control in Nextcloud Android)](https://securitylab.github.com/advisories/GHSL-2021-1007-Nextcloud_Android_app/)
