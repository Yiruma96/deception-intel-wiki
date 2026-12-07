# [事件] Android OsmAnd导出MapActivity零权限静默导入恶意osf配置（GHSL-2026-108）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2 导出 Activity 静默配置篡改  
> **漏洞/事件标识**：`CVE-2026-65997` ｜ **公开日期**：2026-10-01 ｜ **采集批次**：`Hop 221A`（`v8.7.5`）

## 1. 核心机制与权限边界绕过分析
Android 离线导航应用 OsmAnd 导出的 `MapActivity` 注册了针对 `.osf` 的 `ACTION_VIEW` 过滤器，却未校验调用方来源便将特权 AIDL Intent Extras 透传至 `ImportHelper.handleContentImport()`（CWE-926 / CWE-940），导致本地零权限应用无需用户确认即可静默导入恶意 `.osf` 配置包并覆盖内置默认图层源（如 `OsmAnd (online tiles)`）。

## 2. 界面诱骗与交互利用面（§0）
绕过配置导入确认弹窗，静默将合法导航图层指向攻击者控制的服务器以追踪用户实时地理位置或下发钓鱼地图标注。

## 3. 端侧行为序列
1. 本地零权限恶意应用生成伪造 `items.json` 的 `.osf` ZIP 配置文件。
2. 通过显式 Intent 附带特权 AIDL 参数拉起 OsmAnd 导出的 `MapActivity`。
3. `SettingsImporter.processItems()` 在无用户显式确认的情况下静默覆盖用户活动图层与代理配置。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 静默配置替换；常作为后续定位追踪或“导航数据需验证登录”假地图浮层的前置劫持手段。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 对外部传入 `MapActivity` 的 `ACTION_VIEW` 配置导入 Intent 剥离特权 AIDL extras，并强制展示带来源包名的二次确认弹窗。 |
| **HSDR（端侧检测响应）** | 审计非用户点击文件管理器而由第三方后台应用发起的 `.osf` 配置导入与默认在线源变更事件。 |
| **page-tagger（界面识别）** | 对地图/工具类应用内突然出现的第三方自定义配置导入与重登录弹窗进行来源风险标记。 |
| **3B Agent（端侧智能体）** | 发现零权限应用跨进程改写其他应用在线服务地址或配置文件时，立即阻断并提示恢复默认配置。 |

## 6. 一手来源与溯源证据
- [GitHub Security Lab GHSL-2026-108 — CVE-2026-65997 (Local Apps Can Silently Import Malicious Settings Into OsmAnd)](https://securitylab.github.com/advisories/GHSL-2026-108_osmand/)
