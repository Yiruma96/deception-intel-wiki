# [事件] Android OsmAnd导出OsmandAidlServiceV2自动放行零权限窃取GPS与路径穿越写文件（GHSL-2026-109）

> **所属分类**：`[高危权限诱导] Permission Inducement` ｜ **平台**：Android ｜ **细分缺口**：A2 导出无权限 AIDL 服务零交互窃取实时 GPS 与任意写文件  
> **漏洞/事件标识**：`CVE-2026-65995` ｜ **公开日期**：2026-10-01 ｜ **采集批次**：`Hop 223A`（`v8.8.5`）

## 1. 核心机制与权限边界绕过分析
OsmAnd `5.3.3` 将 `OsmandAidlServiceV2`（及 V1）导出且未声明任何 `android:permission`，同时 `OsmandAidlApi.isAppEnabled()` 对任意本地绑定方自动放行，使零权限恶意应用无需任何用户交互即可调用全部 97 个 AIDL 方法，包括通过 `getAppInfo` 静默窃取实时高精度 GPS 坐标，以及通过 `copyFileImpl` 实施路径穿越写文件。

## 2. 界面诱骗与交互利用面（§0）
彻底绕过 Android 定位权限弹窗与系统绿色定位隐私指示器归因（定位调用归属于合法导航软件 OsmAnd），攻击者在用户无感知下持续追踪实时行踪。

## 3. 端侧行为序列
1. 零权限恶意应用在后台直接调用 `bindService()` 绑定导出的 `net.osmand.aidl.OsmandAidlServiceV2`。
2. `isAppEnabled()` 自动批准该未知调用包名，开放全部 97 个特权 AIDL 接口。
3. 恶意应用周期性调用 `getAppInfo` 静默收割高精度实时 GPS 轨迹，并可借 `copyFileImpl` 实施路径穿越文件写入。

## 4. 典型诱骗话术 / 弹窗主体伪造特征
> 免弹窗定位隐私窃取；绿色定位提示归因于正版导航应用，极大降低受害者警觉。

## 5. 四层协同防御矩阵（SCHEMA v2.3）
| 防御层 | 检测与拦截策略 |
| :--- | :--- |
| **SG（系统守卫）** | 为导出 AIDL 服务强制配置签名级权限并在 `isAppEnabled()` 实行默认拒绝 + 用户显式白名单弹窗确认。 |
| **HSDR（端侧检测响应）** | 审计无 `ACCESS_FINE_LOCATION` 权限的第三方应用频繁 `bindService` 绑定导航类应用导出 AIDL 服务的异常行为。 |
| **page-tagger（界面识别）** | 对伪装“免定位权限天气/出行小组件”的应用安装引导页标注潜在跨应用定位代理风险。 |
| **3B Agent（端侧智能体）** | 发现零定位权限应用与导航软件保持高频 AIDL 绑定并伴随规律性坐标外传，立即阻断并告警。 |

## 6. 一手来源与溯源证据
- [GitHub Security Lab GHSL-2026-109 — CVE-2026-65995 (Local Apps Can Steal Location Data and Write Files Through OsmAnd)](https://securitylab.github.com/advisories/GHSL-2026-109_osmand/)
